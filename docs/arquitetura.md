# Arquitetura do túnel

O mestre Modbus estava fora dos dois módulos. O uBox do ED100 era cliente TCP; o do inversor era servidor TCP. Esses papéis nada mudavam no barramento: o ED100 fazia o pedido, e o SIW500H respondia.

A UART opera a 9.600 bit/s nos seis sketches. Cada ponta controla a direção do transceptor RS485, espera a saída dos bytes com `Serial.flush()` e usa uma pausa de 5 ms para fechar o quadro recebido. Os sketches também tratam o retorno ao modo de recepção para reduzir eco e confusão na troca de direção.

O TCP é um fluxo de bytes, por isso o código usa um cabeçalho para recuperar a divisão entre mensagens:

| Campo | Uso histórico |
| --- | --- |
| Assinatura `A5 5A` | Procurar o começo do envelope. |
| Sequência de um byte | O servidor reaproveita a sequência do pedido na resposta. |
| Tamanho de dois bytes | Byte menos significativo primeiro. |
| Conteúdo | O quadro RTU conserva o CRC. Mensagens de manutenção também usam o envelope. |

A conexão usa a porta 1502. A sequência era transportada, mas o cliente não a comparava com o pedido pendente antes de encaminhar a resposta. O CRC é uma checagem de integridade do quadro, não uma autenticação. Este formato não é o cabeçalho MBAP do Modbus TCP.

As duas pontas tinham uma página de diagnóstico com atividade TCP e RS485, falhas de envio e recepção, contadores de CRC, últimos quadros e ações de reconexão. Os contadores ajudavam a localizar em qual ponta investigar, mas não formalizavam uma entrega ponta a ponta dentro do prazo do mestre externo.
