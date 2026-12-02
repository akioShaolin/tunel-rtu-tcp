# Proveniência

| Material de origem | Destino |
| --- | --- |
| `15.tunel_rtu_tcp/{master_client,slave_server}/` | `firmware/15/` |
| `16.tunel_rtu_tcp v2/{master_client,slave_server}/` | `firmware/16/` |
| `18.tunel_rtu_tcp v3/{master_client,slave_server}/` | `firmware/18/` |
| Foto da montagem e conversa de estudo | `media/capa.webp` e `media/reflexao-sobre-o-tunel.webp`, cópias web já revisadas. |
| `py4.ModbusTCP/tcpdata.py` e `tcpdata2.py` | Clientes Python de Modbus TCP; ficam no acervo privado com os CSVs originais. |
| `py6.TCPserver/tcpserver.py` | Receptor TCP genérico de teste, sem interpretação do envelope; permanece privado. |
| `15.tunel_rtu_tcp/_prototipo obsoleto/` | Protótipo separado de gateway. Fontes, configuração, esquemas, desenho e backups permanecem privados. |
| Par histórico [preservado no Grid Export Lab](https://github.com/akioShaolin/grid-export-lab/tree/c7c7674dc12fce81c1b2ef3026a0012d55c28e2d/01-rtu-tcp-tunnel) | Referência fixa, com configuração separada e a mesma estrutura de keepalive e CRC da geração 18. Isso não identifica a versão instalada durante o ensaio. |

Os seis originais conferem com o ZIP. Nesta árvore, só as credenciais, os identificadores de rede e os endereços foram substituídos por exemplos; a máscara genérica e o comportamento histórico foram mantidos. As cópias usam endereços de documentação, não a rede do ensaio.

O primeiro cliente Python é uma sonda de registradores por Modbus TCP. O segundo consulta em intervalos, decodifica os valores e grava CSV no computador; os endereços de seus blocos coincidem com os do espelho DTSU666. São experimentos do lado do computador que apoiam o monitoramento, não clientes do envelope próprio do túnel. O polling autônomo no ESP é evidência dos sketches de medidor, não desses programas Python.

O protótipo obsoleto tem uma versão modular e variantes `final` a `final_v5`. Há código de serviços Modbus RTU/TCP, tabela de registradores e interface web. Na `final_v5` aparece uma chamada de leitura RTU junto de registradores expostos ao TCP. Isso mostra que ideias de gateway já eram exploradas, não que esse fosse o firmware do ensaio ou uma versão final. Os desenhos são registros de projeto e não comprovam fabricação. Além de configurações e dados de instalação, há marca e material de atribuição pendente; por isso não foram incorporados.

Os estudos de leitura do DTSU666 e de passagem serial mantêm suas cópias públicas no [Gateway Modbus](https://github.com/akioShaolin/gateway-modbus). O rascunho serial conserva o crédito histórico no cabeçalho. Não há nova cópia desses arquivos aqui.
