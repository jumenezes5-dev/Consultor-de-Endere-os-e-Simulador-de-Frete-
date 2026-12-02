Consultor de Endereços e Simulador de Frete

Automação desenvolvida em Python para agilizar a consulta de endereços a partir do CEP e realizar o cálculo dinâmico de frete por estado, mantendo um registro organizado de todas as buscas realizadas.

 Funcionalidades

* Validação de Entrada: Limpa caracteres especiais (como pontos e traços) e verifica se o CEP possui exatamente 8 dígitos numéricos antes de iniciar a busca.
* Consulta Redundante de APIs: Integração com a BrasilAPI e a ViaCEP, garantindo maior estabilidade e disponibilidade na obtenção de logradouro, bairro, cidade e estado (UF).
* Simulação de Frete Regional: Calcula automaticamente o valor estimado de entrega com base na Unidade Federativa de destino (com tarifas diferenciadas para Bahia, demais estados do Nordeste, Sudeste e outras regiões).
* Persistência de Dados: Exporta e atualiza automaticamente o histórico completo de consultas e valores calculados em uma planilha (historico_ceps.csv), pronta para ser aberta no Excel ou Google Planilhas.

 Tecnologias Utilizadas

* Python 3
* Requests: Consumo de APIs REST e tratamento de requisições HTTP.
* CSV: Criação, leitura e escrita de arquivos tabulares.
* OS: Verificação e gerenciamento de arquivos no sistema operacional.
* BrasilAPI & ViaCEP: Fontes externas de dados de endereçamento postal.
