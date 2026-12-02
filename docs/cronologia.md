# Cronologia

1. A primeira pergunta era como evitar um novo trecho longo de RS485 onde a rede já existia. Estudos de leitura de medidor e de passagem serial ajudaram a entender o que acontecia antes da rede.
2. Nos três pares preservados, experimentei, nesta ordem, o encapsulamento com CRC e diagnóstico, as retentativas de recepção com filtro de pedido e keepalive, e o keepalive binário com outro tratamento de CRC. Os nomes descrevem as abordagens; a [proveniência](proveniencia.md) liga cada par ao seu lugar no acervo.
3. O ensaio em campo pôs dois uBox entre um ED100 e um SIW500H. Há registro de leitura no portal de 30/01/2026, mas o túnel não alcançou a confiabilidade necessária para o uso pretendido. Não associo essa captura a um dos três pares nem a uso contínuo. A ordem dos pares não data cada ajuste nem fixa sua relação com o ensaio.
4. A comunicação irregular e o retorno tardio deixaram a ideia de transparência em aberto. Depois, passei a separar o trabalho local da consulta pela rede. As experiências se sobrepuseram; não há uma data única para a mudança.

![Pergunta registrada na época sobre o tempo de resposta do túnel](../media/reflexao-sobre-o-tunel.webp)
