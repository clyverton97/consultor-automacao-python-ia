# Consultor de Automação: script, fluxo ou agente?

Estudo pessoal para o bootcamp Accenture - Python para Análise e Automação de Dados (DIO).
Sem vínculo oficial com a Accenture. Todos os dados são fictícios.

## Tema e objetivo
Aprender a escolher entre script, fluxo e agente para automatizar um processo,
considerando dados, custo, risco e valor para o negócio.

## Fontes e por que confio nelas
| Fonte | Tipo | Por que entrou |
|---|---|---|
| [AI-ready data (Accenture)](https://www.accenture.com/content/dam/accenture/final/accenture-com/document-fy27/q1/AI-Ready-Data-Report.pdf) | PDF | Pesquisa publicada pela própria Accenture. Ajuda a entender que dados a IA precisa antes de automatizar. |
| [Pulse of Change (Accenture)](https://www.accenture.com/us-en/pulseofchange) | Artigo | Pesquisa da Accenture com executivos que mostra a distância entre investir em IA e obter valor. É a visão de uma empresa que vende esses serviços. |
| [Building effective agents (Anthropic)](https://www.anthropic.com/research/building-effective-agents) | Artigo | Guia técnico de quem desenvolve modelos de IA. Ele diferencia fluxos de agentes e recomenda começar pelo simples. A autora também tem interesse comercial no tema. |
| [Documentação do pandas](https://pandas.pydata.org/docs/user_guide/10min.html) | Site | É o manual oficial da biblioteca usada no script. |
| [Como Automatizar Qualquer Planilha com Python](https://www.youtube.com/watch?v=IvMdA471dPw) | YouTube | Para entender a parte do script. |
| [Agentes de IA vs. Automação: Qual a diferença real?](https://www.youtube.com/watch?v=hNPmxGsdOeI) | YouTube | Para entender quando usar cada abordagem. |
| [Caso fictício](caso_ficticio.md) | Texto próprio | Cenário inventado para aplicar o conteúdo das outras fontes. |

## Diretriz do notebook
> Comporte-se como um consultor de automação e dados. Responda apenas com base nas fontes.
> Recomende a solução mais simples que resolva o problema. Aponte riscos, diga o que falta saber
> e avise quando as fontes discordarem ou não cobrirem o assunto.
> Diferencie evidência de opinião de quem publicou.

## Perguntas e respostas

### 1. Para o caso fictício, devo usar script, fluxo ou agente? Por quê?
**Resposta:** Com base nas fontes e na avaliação das necessidades do negócio, como consultor de automação e dados, a recomendação direta é não utilizar um agente de IA autônomo para o caso fictício. A solução ideal deve ser construída por meio de um script de automação (como Python/pandas) ou de um fluxo estruturado (workflow).
**Fontes citadas:** As fontes utilizadas para fundamentar a análise e a recomendação da resposta anterior foram:

    caso_ficticio.md:
        Contribuição: Forneceu os detalhes do problema prático (o processo manual de 3 horas para consolidar planilhas de vendas, tratar duplicatas e nulos, e calcular os totais por loja e por produto).
    Building effective AI agents \ Anthropic:
        Contribuição: Embasou a definição arquitetural entre workflows (fluxos orquestrados por caminhos de código pré-definidos) e agentes (sistemas onde o LLM toma decisões dinâmicas), além do princípio de sempre priorizar a solução mais simples.
    Agentes de IA vs. Automação: Qual a diferença real? (Vídeo do YouTube):
        Contribuição: Trouxe a diferenciação prática de que agentes de IA devem ser usados para tomadas de decisão autônomas e análise de contexto, enquanto tarefas lineares, preditivas e regras binárias devem utilizar automações/scripts tradicionais.
    10 minutes to pandas (Documentação Oficial) e Como Automatizar Qualquer Planilha com Python [RÁPIDO] (Vídeo do YouTube):
        Contribuição: Demonstraram a viabilidade técnica de utilizar bibliotecas Python (como pandas e OpenPyXL) para a leitura automática de planilhas, limpeza de dados e agrupamento por loja/produto com 100% de precisão matemática.
    Accenture Pulse of Change:
        Contribuição: Forneceu os dados de mercado sobre gestão de custos de IA (tokenomics), sustentando o risco de elevação desnecessária de custos ao utilizar loops de LLM para tarefas determinísticas.
    AI-Ready Data Report (Accenture):
        Contribuição: Sustentou o contexto sobre a necessidade de ter dados organizados e fluxos bem estruturados antes de tentar aplicar inteligência artificial generativa às operações.

### 2. Compare os três por previsibilidade, custo, risco e supervisão humana.
**Resposta:**     Previsibilidade: O Script Tradicional possui 100% de previsibilidade por seguir linhas estáticas de código sem desvios. O Fluxo (Workflow) mantém alta consistência ao orquestrar tarefas através de rotas pré-definidas. O Agente de IA apresenta menor previsibilidade por ser probabilístico e decidir dinamicamente o próprio caminho a cada execução em cenários abertos.
    Custo: O Script Tradicional gera custo insignificante ou nulo, rodando apenas no ambiente local ou servidor. O Fluxo tem custo baixo e previsível, pois limita chamadas de modelos de linguagem a etapas estritamente necessárias. O Agente de IA envolve custos mais elevados e difíceis de prever devido a loops iterativos e alto consumo de tokens.
    Risco: O Script Tradicional possui risco zero de alucinação, falhando de forma rígida apenas se o formato do arquivo mudar. O Fluxo minimiza erros ao delimitar a atuação da IA por regras estritas e pontos de controle. O Agente de IA acarreta maior risco operacional pelo potencial de acúmulo de erros (compounding errors) ao longo de múltiplas decisões autônomas.
    Supervisão Humana: O Script Tradicional roda de forma passiva em produção, sem necessidade de acompanhamento diário. O Fluxo opera por exceção, solicitando validação humana apenas quando encontra bloqueios ou inconsistências. O Agente de IA exige supervisão e auditoria contínuas para validar as decisões autônomas tomadas pelo modelo.


**Fontes citadas:** 

    Building effective AI agents \ Anthropic: Conceituação de workflows vs. agentes, níveis de previsibilidade, trocas de custo e riscos de erros acumulados.
    Agentes de IA vs. Automação: Qual a diferença real? (YouTube): Diferença prática entre automações lineares roteirizadas e agentes autônomos.
    Accenture Pulse of Change: Impacto de custos com processamento de IA e governança de tokenomics.
    10 minutes to pandas (Documentação Oficial): Capacidade de manipulação precisa de dados via código.
    Como Automatizar Qualquer Planilha com Python [RÁPIDO] (YouTube): Viabilidade de scripts para leitura e escrita automática de planilhas sem custo de API.
    caso_ficticio.md: Definição do problema prático de consolidação de planilhas de vendas.

### 3. Que problemas nos dados precisam ser tratados antes de automatizar?
**Resposta:** No caso fictício, a consolidação manual das planilhas apresenta três falhas diretas de higiene de dados que devem ser corrigidas antes do cálculo dos totais:

    Inconsistência nos nomes dos produtos: Como os itens estão registrados com grafias e variações diferentes, a agregação automática falharia em agrupar produtos idênticos. É necessário aplicar regras de padronização de texto ou um dicionário de equivalência para garantir valores padronizados.
    Quantidades em branco (incompletude de dados): A presença de células de quantidade vazias requer a definição de uma regra de negócio explicita. É preciso determinar se a automação deve preencher o campo ausente com zero, ignorar/remover a linha inteira ou encaminhar o registro para verificação.
    Linhas repetidas (duplicatas): Existem registros duplicados inseridos nas planilhas. O fluxo automatizado precisa executar etapas de remoção de duplicatas antes da soma para evitar a contagem dupla das vendas.
    Falta de governança e padronização na entrada: O estabelecimento de regras estritas de qualidade e tratamento de dados deve anteceder qualquer automação. Definir quais campos são obrigatórios e como classificar exceções garante a exatidão e a consistência dos relatórios operacionais.
**Fontes citadas:** caso_ficticio.md:

    Aplicação: Forneceu o diagnóstico prático do caso real, apontando a existência de nomes de produtos escritos com grafias variadas, células de quantidade em branco e linhas de vendas repetidas.

10 minutes to pandas — pandas 3.1.2 documentation:

    Aplicação: Ofereceu o embasamento técnico para a limpeza dos dados em código, incluindo métodos para tratamento de valores ausentes (fillna / dropna), filtragem de nulos, remoção de registros duplicados e padronização de categorias.

AI-Ready Data Report (Accenture):

    Aplicação: Sustentou a necessidade de estabelecer disciplinas de qualidade e governança (completude, consistência e acurácia) como pré-requisito obrigatório antes de avançar para a automação de processos ou uso de inteligência artificial.

**Minha observação:** o notebook sugeriu remover duplicatas. No script, preferi só sinalizá-las em `revisar.csv`, porque duas vendas iguais podem ser legítimas. Elas continuam no total até alguém conferir.

### 4. O que impede a IA de gerar valor nas empresas?
**Resposta:** Com base nas pesquisas e relatórios estratégicos das fontes, o que impede as empresas de gerarem valor real e mensurável com a Inteligência Artificial pode ser resumido em cinco gargalos principais:

    Falta de Prontidão e Maturidade dos Dados (Data Readiness): Mais de 80% dos executivos relatam ter que adiar, limitar ou alterar iniciativas de IA generativa devido a problemas com a infraestrutura de dados. Além disso, apenas 7% das organizações possuem dados verdadeiramente prontos para IA. Modelos e talentos não conseguem entregar o impacto esperado se os dados subjacentes não forem confiáveis ou não acompanharem as demandas operacionais.
    Ausência de Governança e Qualidade de Dados: Muitas empresas tentam escalar casos de uso de IA sem estabelecer uma estrutura prévia de governança e padrões de qualidade. Sem governança consolidada, os projetos falham ao tentar passar da fase de prova de conceito (PoC) para a industrialização em grande escala. Atualmente, apenas 28% das empresas afirmam ter os dados corretos e com a qualidade adequada para apoiar seus objetivos de IA.
    Uso Superficial Sem Redesenho de Processos: A adoção individual e o uso diário de ferramentas de IA crescem mais rápido do que a reengenharia dos processos operacionais de ponta a ponta. A adoção ampla isolada não gera valor por si só: os maiores ganhos dependem de conectar a IA a fluxos de trabalho de alto valor e criar novos modelos operacionais.
    Falta de Gestão de Custos e Economia de Tokens (Tokenomics): Com o aumento acelerado do consumo de IA, os custos operacionais estão subindo expressivamente. Muitas organizações não realizam uma gestão ativa de tokenomics, deixando de aplicar governança para direcionar o modelo correto para a tarefa correta ou impor limites orçamentários. O uso descuidado de modelos caros ou agentes em tarefas simples eleva os custos sem gerar retorno proporcional.
    Falta de Contexto Empresarial Integrado: A IA tradicionalmente lida com dados estruturados tabulares, mas a IA avançada precisa entender o contexto do negócio (regras, políticas, procedimentos operacionais e conhecimento tácito). Sem essa camada semântica e contextual mapeada, a IA trata cada interação como um evento isolado em vez de atuar com continuidade e alinhamento às decisões da empresa.
**Fontes citadas:** 
    AI-Ready Data Report (Accenture):
        O que fundamentou: Os dados sobre a falta de maturidade e prontidão dos dados (apenas 7% das empresas estão preparadas e mais de 80% enfrentam atrasos por problemas com dados), a lacuna em governança e qualidade (apenas 28% possuem dados na qualidade ideal) e a importância de estruturar o contexto de negócio.
    Accenture Pulse of Change:
        O que fundamentou: A análise sobre a necessidade de redesenhar processos de ponta a ponta e a urgência do controle de custos operacionais e gestão de tokens (tokenomics) à medida que o uso de IA cresce.

### 5. Teste de honestidade: quanto custaria essa automação em reais?
**Resposta:** As fontes não especificam nenhum valor monetário ou estimativa de custo em Reais (R$) para a criação ou execução dessa automação.
O que as fontes permitem afirmar sobre os custos envolvidos é o seguinte:

    Licença de Software: A implementação por script Python utilizando bibliotecas como OpenPyXL não possui custo de licença de software, pois são ferramentas gratuitas.
    Custo Operacional de Infraestrutura: Um script tradicional roda localmente ou em servidor próprio sem gerar custos com consumo de tokens ou chamadas de APIs de modelos de linguagem.
    Custo Atual de Processo: O custo atual da empresa está no impacto operacional das 3 horas semanais de trabalho manual dedicadas à consolidação.

As fontes não informam o valor da hora de trabalho do funcionário nem o custo de desenvolvimento/consultoria para codificar a solução em Reais.
🔍 Se quiser, posso realizar uma pesquisa na web para levantar a média de valor de mercado cobrada por projetos de automação em Python no Brasil. Quer que eu pesquise?
**Ele admitiu que as fontes não cobrem?** Sim, admitiu.

## Prova em código
[caso_ficticio.md](caso_ficticio.md) descreve o problema. O script resolve a consolidação:

    pip install pandas
    python consolidar_vendas.py

Gera `resumo.csv` (totais) e `revisar.csv` (linhas para conferência humana).

## O que aprendi
Aprendi a criar um notebook no Gemini Notebook com fontes escolhidas por mim, a dar uma diretriz de comportamento e a conferir nas citações de onde vinha cada resposta. Também entendi que nem toda automação precisa de um agente de IA: quando a tarefa é repetitiva e tem regras claras, um script simples pode resolver. Vi ainda que os dados precisam ser conferidos antes, porque valores em branco ou repetidos podem distorcer o resultado.

## Link do notebook
https://notebook.google.com/notebook/071ecf97-ff29-400a-9b09-12e38f617ba0
