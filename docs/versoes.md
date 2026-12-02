# Três gerações de trabalho

| Pasta | Recepção e reconexão | CRC e validação |
| --- | --- | --- |
| 15 | Uma tentativa de receber o envelope antes de fechar a conexão; limites de 3 s na busca da assinatura e na leitura de byte. O servidor já reconhecia `HELLO` e respondia `OK`. | Rejeita pedidos e respostas RTU não vazias com CRC inválido nas duas pontas. |
| 16 | O cliente manda um envelope vazio após 15 s sem atividade; o servidor mantém o reconhecimento de `HELLO`. Até três tentativas de **recepção**, não três reenvios do mesmo pedido. Limites de 8 s para busca da assinatura e leitura de byte. | Adiciona um filtro de estrutura do pedido no servidor. O CRC inválido ainda é descartado nos pedidos e nas respostas submetidas à checagem. No cliente, esta checagem da resposta só roda com pelo menos quatro bytes. |
| 18 | Acrescenta envio binário de manutenção nas duas pontas após cerca de 2 s de inatividade, mantendo a tentativa de `HELLO` no cliente e o tratamento no servidor. As rotinas de recepção não têm um ramo dedicado para separar o envelope binário vazio como controle. | Os caminhos de CRC nas duas pontas incrementam contadores mas não encerram o processamento só por esse resultado. O filtro de estrutura do pedido no servidor ainda pode rejeitá-lo. Uma resposta não vazia pode ser encaminhada mesmo após a falha no CRC. |

Nas três gerações, a espera da resposta RTU no servidor tem limite configurado de 1,5 s e as duas pontas desativam o agrupamento de pequenos envios TCP com `setNoDelay(true)`. Esses são parâmetros de código, não medidas de latência nem o prazo do ED100. As falhas, os limites de espera e os contadores não são comparáveis como se fossem medições de confiabilidade entre versões.

O comportamento histórico foi preservado, inclusive onde contraria os comentários. Os arquivos mais recentes não representam uma recomendação.
