# Limitações e inspeção em bancada

Um quadro visto no RS485 não prova que a outra ponta recebeu. Um envelope recebido não prova que o mestre externo recebeu uma resposta válida a tempo. As pausas para delimitar quadros, a tentativa de leitura em TCP e a espera no segundo barramento fazem parte do tempo total; aumentar o limite dentro do túnel não altera o prazo do ED100.

As páginas de diagnóstico foram feitas para bancada, não para exposição na internet. O mecanismo de reconexão não substitui controle de acesso, e o túnel não é uma estratégia de proteção ou de controle de exportação.

Para inspecionar os sketches, escolha o par de uma mesma pasta e abra cada `.ino` na Arduino IDE com o core ESP8266. Os nomes das pastas já seguem a convenção da IDE. A versão original do core não foi recuperada. As seis cópias sanitizadas foram compiladas em PlatformIO, com placa `esp07`, plataforma Espressif 8266 4.2.1 e Arduino core 3.1.2, sem upload ou teste de hardware. A rede sem fio, as senhas e os endereços são exemplos. Numa bancada isolada, use um mestre e um escravo simulados, sem comandos de escrita e sem acesso à rede de uma instalação. Compare os contadores e a captura em cada ponta, separando tempo de resposta, integridade e reconexão.

O histórico registra um teste real, não valida o firmware para uso em campo ou controle de geração.
