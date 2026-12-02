# Comparação das implementações

Os nomes descrevem os pares guardados. Para a ordem histórica, veja a [cronologia](cronologia.md). As diferenças abaixo descrevem o fonte preservado, não uma comparação de desempenho em campo.

| Comportamento | Encapsulamento, CRC e diagnóstico | Recepção, validação e keepalive | Keepalive binário e CRC |
| --- | --- | --- | --- |
| Recepção TCP | Uma chamada de recepção por pedido ou resposta. Limites configurados de 3 s para busca da assinatura e leitura de byte. | Até três chamadas de recepção; limites configurados de 8 s. | Até três chamadas de recepção; limites configurados de 8 s. |
| Manutenção da conexão | O servidor reconhece `HELLO` e responde `OK`. O cliente não tem envio periódico de manutenção. | O cliente envia um envelope vazio após 15 s sem atividade. O servidor reconhece `HELLO`, mas não tem um ramo dedicado para o envelope vazio. | As duas pontas enviam um envelope binário vazio após cerca de 2 s sem atividade. Há também um caminho de `HELLO` no cliente, com limite de 15 s; o servidor continua respondendo a ele. Os envelopes vazios não têm um tratamento dedicado na recepção. |
| CRC e descarte | CRC inválido leva ao descarte dos pedidos e das respostas não vazias submetidas à validação nas duas pontas. | CRC inválido descarta pedidos e respostas validadas. O cliente só verifica o CRC da resposta a partir de quatro bytes; no servidor, há também um filtro de estrutura do pedido. | Os caminhos de CRC somam falhas, mas não descartam o quadro só por causa delas. O filtro de estrutura ainda pode rejeitar um pedido no servidor. Uma resposta não vazia pode seguir mesmo com CRC inválido. |

### Comportamento compartilhado

- **Encapsulamento:** a pausa no RS485 delimita o quadro. As duas pontas usam o [envelope próprio](arquitetura.md), com assinatura, sequência e tamanho; ele transporta o quadro RTU com o CRC, sem convertê-lo em Modbus TCP padrão.
- **Retentativas e reconexão:** tentar receber de novo não é reenviar o mesmo pedido RTU. Quando se esgotam as tentativas ou o envio falha, o código encerra o socket e o cliente volta a tentar conectar. O servidor aceita uma conexão por vez. Há recuperação de Wi-Fi, limite de ociosidade TCP de 10 min baseado no último tráfego contabilizado e `setNoDelay(true)` nas duas pontas.
- **Timeouts:** a espera da resposta RTU no servidor tem limite configurado de 1,5 s nos três pares. Os limites de leitura TCP da tabela não são latência medida, prazo total da transação nem prazo de espera do ED100.
- **Diagnóstico:** as duas pontas expõem na web a atividade RTU/TCP, falhas, CRC, últimos quadros e ações de reconexão. Um contador pode registrar uma falha sem dizer se houve descarte ou entrega. A mesma unidade de contagem no painel não comprova que os sketches trataram a falha do mesmo jeito.

O comportamento histórico foi preservado, inclusive onde contraria os comentários. Nenhum par representa uma recomendação para uso em campo.
