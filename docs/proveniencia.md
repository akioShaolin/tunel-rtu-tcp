# Proveniência

| Material de origem | Destino |
| --- | --- |
| Foto da montagem e conversa de estudo | `media/capa.webp` e `media/reflexao-sobre-o-tunel.webp`, cópias web já revisadas. |
| `py4.ModbusTCP/tcpdata.py` e `tcpdata2.py` | Clientes Modbus TCP classificados na família DTSU666 do Gateway Modbus. Originais e CSVs continuam no acervo privado. |
| `py6.TCPserver/tcpserver.py` | Cópia em `tests/transporte/tcpserver.py`, sem interpretação do envelope; a escuta está limitada ao computador local. |
| Protótipo de papéis e transferência de registradores | Arquivado junto ao Gateway Modbus sob o nome público Meter Smart Gateway. Nenhum desenho ou arquivo de backup integra este Git. |
| Par histórico [preservado no Grid Export Lab](https://github.com/akioShaolin/grid-export-lab/tree/c7c7674dc12fce81c1b2ef3026a0012d55c28e2d/01-rtu-tcp-tunnel) | Referência fixa, com configuração separada e a mesma estrutura de keepalive e CRC do par `keepalive-binario-crc`. Isso não identifica o código instalado durante o ensaio. |

## Os três pares do túnel

Os caminhos de origem são relativos à pasta privada `Tunel TCP/`; os caminhos públicos são relativos à subpasta `publicacao/`. Cada diretório da tabela guarda os mesmos nomes Arduino, `master_client/master_client.ino` e `slave_server/slave_server.ino`.

| Pasta original do acervo | Caminho público anterior → atual | Característica que dá nome ao par |
| --- | --- | --- |
| `15.tunel_rtu_tcp/` | `firmware/15/` → [`firmware/encapsulamento-crc-diagnostico/`](../firmware/encapsulamento-crc-diagnostico/) | Delimita e encapsula os quadros; descarta CRC inválido nos fluxos validados e expõe diagnóstico web. |
| `16.tunel_rtu_tcp v2/` | `firmware/16/` → [`firmware/recepcao-validacao-keepalive/`](../firmware/recepcao-validacao-keepalive/) | Retentativas de recepção, filtro de estrutura no servidor e envelope vazio de manutenção no cliente. |
| `18.tunel_rtu_tcp v3/` | `firmware/18/` → [`firmware/keepalive-binario-crc/`](../firmware/keepalive-binario-crc/) | Keepalive binário nas duas pontas; erro de CRC contado sem necessariamente descartar o quadro. |

O autor confirma a ordem relativa destes três pares: **15 → 16 → 18**. Os números são identificadores do acervo pessoal, não números de versão; os sufixos antigos foram mantidos acima só para localizar os originais. A lembrança de outra entrada com o número 16 em estudos do DTSU666 não contradiz a presença de dois sketches de túnel na pasta aqui identificada. O número isolado não basta para classificar um arquivo. As datas de cada ajuste e o pareamento entre cada sketch e as capturas de campo não estão estabelecidos.

### SHA-256

Os hashes abaixo distinguem o original da cópia sanitizada. A renomeação não altera os seis arquivos públicos. Na comparação com os originais, as diferenças são de credenciais, endereços e rótulos que exibiam identificadores de rede; a lógica foi preservada.

| Pasta original (ID) | Sketch | Original privado | Cópia pública |
| --- | --- | --- | --- |
| 15 | `master_client.ino` | `5349b94b976fb706974e37266fcbdd0cc6b3f65a6cb34c5cefa31aeef263c0e5` | `d35704b0c312abcba15f01620651a7793e94f1d8c444c21496f419c9b6416c25` |
| 15 | `slave_server.ino` | `ae4dbd82c609039a5861779ca85ef6101732ab9cfed81540b99a727cd89c2891` | `0b0eb7ee1c124dac451fb5118b717c8699610509e65915521c437d732b959e53` |
| 16 | `master_client.ino` | `c3571560421cee6723be31b2a42292b15bd0b05c111133e47cd1cd2df6e9cce4` | `f7cbad6e5b88f103e37958c0bee4f6eab55090073c52b789b821aca4f799ef8e` |
| 16 | `slave_server.ino` | `9f4f0d50f6cc07993472cd181d26b070ea79cad7c152b0ff6db2785a4370e3aa` | `314ad048ff2d91d8367eb1b987904f6abfcc0f8817c87fbafec0395d9c4629de` |
| 18 | `master_client.ino` | `eb922015241987c8e95a67a227f2d75f857debd41cd3d1282104990fdf6fdb7c` | `809db31ef8f28440468eb5b49384229f215b4f051636f11e7ba795ef34940a27` |
| 18 | `slave_server.ino` | `236d4a3c4ca0ce817648aac45747ff9e8189e79517adcb460414ceab57d5c26d` | `df3018eca07267721dbd1bf858ef0e487f8cd8b779f5aab157e843ab83fb526d` |

## Outros registros

O primeiro cliente Python é uma sonda de registradores por Modbus TCP. O segundo consulta em intervalos, decodifica os valores e grava CSV no computador; os endereços de seus blocos coincidem com os do espelho DTSU666. São experimentos do lado do computador que apoiam o monitoramento, não clientes do envelope próprio do túnel. O polling autônomo no ESP é evidência dos sketches de medidor, não desses programas Python.

O Meter Smart Gateway experimentava opções de papel e tabelas locais. Esses fontes não são as pontas do túnel nem provaram emulação entre medidores. O acervo privado guarda os rascunhos e a identidade histórica; a documentação pública do Gateway usa o nome neutro.

Os estudos de leitura do DTSU666 e de passagem serial mantêm suas cópias públicas no [Gateway Modbus](https://github.com/akioShaolin/gateway-modbus). O rascunho serial conserva o crédito histórico no cabeçalho. Não há nova cópia desses arquivos aqui.
