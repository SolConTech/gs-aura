A constituição são regras inegociáveis que devem ser aplicadas pelos agentes na ideação, desenvolvimento, revisão e documentação
>Os agentes devem considerar as matérias da tarefa (TASK.md/prompt usado) sendo desenvolvida e as regras gerais, tentando ao máximo considerar apenas o que for relevante da matéria para a tarefa, ainda estanto atento ao resto

# Regras Gerais  
- Projeto deve se comunicar com o SPEC.md, ou seja, problema, solução, diferenciais e público, principalmente na parte da documentação.
- tasks pequenas e verificáveis (Pense no escopo global, mas foqe no que está fazendo e não se desvie)
- commits pequenos e descritivos  (Sugerir quando dar commits)
- branches curtas por feature (nunca trabalhe direto na main, se identificar isso AVISE)
- criação de Pull Request após finalização
- revisão obrigatória do PR, a revisão deve verificarse o código atende a task e se ele roda, se o revisor ou seu agente achar que caberia algo além da task isso deve ser notificado ao scrum master (já que o objetivo não é se fechar para ideias fra do papel)
- documentação do que foi feito (Atualização de specs, trello e verificação de integralidade)

# Convenções para Java
- Código deve ser semelhante ao diagrama (vice-versa)
- Apenas conceitos aprendidos em aulas:
	- POO deve ser aplicado (sobrescrita, interfaces, sobrecarga, getters, setter, construtores)
	- try-catch simples (com throw new exception e e.geMessage)
	- Estruturas de repetição e escolha (While, Do-While, For, Switch-case,)
	- Janelas (JFrame e classes relacionadas, com uso de imagens)
	- JOPtionPane (confirmation, input, message, com ícones, títulos, mensagens)
	- Conceitos mais básicos de Java
	- Classe Math
	- Parciação
	- String.format
	- LocalDatetTime, DataTimeFormatter, Period (e classes relacionadas)
- classes em PascalCase  
- métodos em camelCase  
- Uso de boas práicas de programação seguindo convenções básicas e o conceito de domain Drive Design
- Uso de LocalDateTime/LocalDate/localTime ao invés de classes depreciadas como Date/Time/DateTime
- Proibidos métodos na classe main (A não ser que tenha uma justificativa aceitável, que comunique o porque e que mostre que aquilo é permitido no DDD e POO)
- Validação de atributos ao máximo com try-catch, evitando valores não permitidos das regras de negócio, e configurando valores padrão caso os recebidos não sejam aceitos.
##### REGRAS de NEGÓCIO do JAVA:


# Frontend  
  
- scripts no head (não no final do body) usando defer (atributo depois de src)
- Nunca usar CSS ou JS inline
- Vai usar HTML, CSS e Javascript apenas, ou seja, Proibido uso de frameworks, modulos de node (pasta node_modules reprova o projeto), REACT, bibliotecas externas, modelos de sites pré-existentes e outros. (todos reprovam o projeto)
- Arquitetura de pastas e arquivo organizados seguindo convenção básica (/css, /js, /assets e /paginas)
- Códigos organizados com comentários úteis
- HTML perfeito : semântico, com hierarquia de títulos correta, organizado, limpo e identado facilitando leitura e manutenção
- CSS Modular e reutílizável (Que use a metodologia B.E.M.)
- ARIA-label e acessibilidade para itens necessários
- Design moderno, considerando as tendencias, usando CSS apenas
- DESIGN E UI. O site deve seguir boas práticas de interface: Paleta de cores consistente e tipografia legível, Hierarquia visual clara, Layout limpo e alinhado, Uso correto de espaçamento e ícones
- Consistencia visual em todas as páginas
- responsividade obrigatória usando @media-queries no css (Mobile first), o menu mobile dev ser hamburguer, imagens e textos devem se adaptar corretamente.
- Interatividade (Javascript), deve ter funcionalidades dinâmicas: Menu responsivo funcional, Modal, slider, tabs ou acordeon (por exemplo), Feedback visual ao usuário, Validação do formulário, Uso de eventos JS, com boas práticas de JavaScript.
- Menu funcional e lógico em todas as páginas
- Padrões W3C recomendados


# Database
- Modelos devem ser construídos no Oracle Data Modeler
- Entidades com todas as letras em maiúsculo sem acentos ou caracteres especiais a não ser _ usado como espaço.
- Atributos seguindo regras de convenção básicas, e usando mnemônicos em português, com 'dt' para data.
- mnemônico da PK no padrão id_
- apresentar nomenclaturas claras e padronizadas. 
- nomes devem ter significado dentro do contexto da solução
- utilizar notação Engenharia da Informação (Crow’s Foot);
- aplicação mínima da 1ª Forma Normal (1FN), evitando atributos multivalorados e repetição de grupos de dados.
- Compatibilidade com Oracle Database (Scripts)
- Utilização do Oracle SQL Developer (Scripts) 

- Evitar ao máximo complexidades e conceitos além das regras descritas acima.

# Python

- Priorizar conceitos aprendidos em aulas (mas não só), deve ter pelo menos um uso de todos eles:
	Básico de programação em python, Decisão e seleção: if-elif e else, e match-case • Estruturas de repetição: while e for • Estrutura de dados Sequências: Listas (list), Tuplas (tuple) e strings. • Subalgoritmos – função e procedimento: def • Passagem de parâmetros e retorno de função

- Deve ser apenas em um arquivo python, não criar vários arquivos
- Se estiver no escopo do projeto, é permitido que os subalgoritmos (funções) estejam em arquivos separados
(arquivo a parte) e importados (via import) pelo programa principal. (Evite isso ao máximo)
- nomenclaturas devem seguir convenções de python
- código enxuto, sendo o máximo reaproveitável possível
- Evitar uso de estruturas globais
- Para facilitar a compreensão da solução pelo usuário, aplique o conceito de Usabilidade: Formate dados, mostre o
formato dos dados pedidos e apresentados, deixe a leitura agradável tanto do input quanto do output

# AI & Chatbot
- Chatbot deve ser construido no Watson Assistant da IBM Cloud
- Chatbot deve ser integrado ao Telegram usando Node-RED
