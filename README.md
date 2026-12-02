# Túnel RTU sobre TCP

Eu já tinha uma rede entre os dois pontos. Em vez de puxar outro cabo de comunicação, tentei usar dois SolarView uBox reaproveitados para transportar uma conversa Modbus RTU que já existia.

![ED100 e um dos módulos reaproveitados na montagem do túnel](media/capa.webp)

```text
ED100 ─ RS485 ─ uBox cliente ═ TCP com envelope próprio ═ uBox servidor ─ RS485 ─ WEG SIW500H
                    pedido →                                  ← resposta
```

O ED100 continuava decidindo o que ler. Os uBox apenas encaminhavam os quadros RTU, com o CRC, dentro de um envelope próprio. A porta 1502 e a conexão TCP **não** tornam esse transporte Modbus TCP padrão.

## O ensaio

Algumas leituras apareceram no portal de monitoramento; muitas respostas se perderam. Usei um sniffer RS485 para separar o que aparecia no fio do que realmente atravessava a rede e chegava ao ED100 dentro do prazo. Tempos de espera, nova recepção e reconexão entraram nos sketches, mas a operação não ficou confiável. O experimento está arquivado como aprendizado, não como firmware de produção.

Os pares abaixo são implementações históricas do túnel. Os nomes descrevem o que distingue cada conjunto, não versões nem níveis de confiabilidade.

| Implementação | Cliente TCP | Servidor TCP |
| --- | --- | --- |
| Encapsulamento, CRC e diagnóstico web | [master_client](firmware/encapsulamento-crc-diagnostico/master_client/master_client.ino) | [slave_server](firmware/encapsulamento-crc-diagnostico/slave_server/slave_server.ino) |
| Retentativas de recepção, filtro de pedido e keepalive do cliente | [master_client](firmware/recepcao-validacao-keepalive/master_client/master_client.ino) | [slave_server](firmware/recepcao-validacao-keepalive/slave_server/slave_server.ino) |
| Keepalive binário nas duas pontas e CRC contado sem descarte automático | [master_client](firmware/keepalive-binario-crc/master_client/master_client.ino) | [slave_server](firmware/keepalive-binario-crc/slave_server/slave_server.ino) |

Leia [arquitetura](docs/arquitetura.md), [cronologia](docs/cronologia.md), [comparação das implementações](docs/comparacao-implementacoes.md), [limitações e bancada](docs/limitacoes.md) e [proveniência](docs/proveniencia.md).

## O que mudou depois

O [Gateway Modbus](https://github.com/akioShaolin/gateway-modbus) pôs a operação do lado do equipamento. No [Grid Export Lab](https://github.com/akioShaolin/grid-export-lab), o controle da geração foi uma pergunta à parte. O [par do túnel preservado no commit histórico](https://github.com/akioShaolin/grid-export-lab/tree/c7c7674dc12fce81c1b2ef3026a0012d55c28e2d/01-rtu-tcp-tunnel) continua no mesmo endereço.

Os clientes Python que consultam registradores do DTSU666 sobre Modbus TCP são do outro projeto, não do túnel. Aqui fica um [receptor TCP de teste](tests/transporte/tcpserver.py), com endereço ajustado para loopback: registra bytes sem interpretar o envelope e não substitui nenhuma das pontas.

## Verificação local

`python -B -m unittest discover -s tests -v` confere a estrutura dos sketches e as configurações de exemplo. Não compila Arduino nem testa equipamento.

## Licença

[MIT](LICENSE) — Pedro Akio Sakuma, 2025-2026. As dependências externas, como o core Arduino para ESP8266, não estão incluídas e mantêm suas próprias licenças.
