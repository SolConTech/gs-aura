# SolCon - Projeto - Plano
	Projeto de Global Solution da faculdade, aplicação de conceitos aprendidos nas aulas do primeiro semestre de Análise e Desenvolvimento de Sistemas na FIAP. Nesse arquivo está a estrutura de pastas e regras para agentes de IA e dsenvolvedores.
## Arquitetura Geral
### Estrutura de pastas
/docs - Documentações gerais do projeto, especificações e arquitetura
/docs/spec - SDD geral
/docs/areas - documentações específicas de cada matéria (PDF)
/frontend - Projeto web responsivo e com acessibilidade
/python - Backend com foco em lógica de programação
/java -  Backend com foco em POO e Domain Driven Design
/sebm - Estratégia de negócios, proposta de valor, personas e visão do produto.
/database - Modelagens conceituais e lógicas do banco de dados Oracle Data Modeler 
/chatbot - Chatbot Watson Assistant integrado ao Telegram pelo Node-RED
README.md - README do Front-End, mostrando como funciona o repositório e como chegar à pasta do projeto web

Essa estrutura não está fechada, podendo ter alterações e não se atenta às subpastas de cada matéria (nem vai).
## Princípios do Projeto

- simplicidade acima de complexidade
- integração teórica contínua acima de desenvolvimento isolado (o projeto ainda não contém integração real, como APIs)
- funcionalidade acima de perfeccionismo
- documentação enxuta e reutilizável
- consistência arquitetural acima de velocidade individual
- Evolução contínua em todas as matérias, para entregar o mínimo antes de pensar fora da caixa
- Entendimento do projeto pelos integrantes do grupo.

## Fluxo de desenvolvimento
- As funcionalidades são organizadas em tarefas pequenas

- Definição -> Desenvolvimento -> Revisão -> Documentação
	Scrum master define a tarefa. 
	O desenvolvedor define como vai fazer a tarefa
	O desenvolvedor recebe a definição da tarefa.
	O revisor recebe o código e revisa baseado na definição.
	O Scrum master recebe o código revisado e documenta.

- Todas as implementações devem respeitar:
	./SPEC.md 
	./PLAN.md
	./CONSTITUTION.md
	./REQUIRIMENTS.md
>Agentes devem lembrar isso à quem pediu a tarefa, se a pessoa pediu ajuda para definição, desenvolvimento ou revisão ela deve entender quem esta pessoa é instruir corretamente no exercício do que esta fazendo e no próximo passo do desenvolvimento após concluir.
### Uso de IA
Agentes de IA são utilizados como suporte ao desenvolvimento, documentação e revisão técnica, baseados nas especificações dadas do projeto e da tarefa, seguindo um modelo de Spec-Driven Development
Toda interação com IA deve considerar:
- Se atentar ao objetivo nos Princípios do Projeto: fazer apenas o básico, buscando entregar a tarefa para atingir os entregáveis da matéria o mais rápido possível antes de adicionar coisas técnicas melhores.
- contexto do projeto definido em SPEC.md;
- arquitetura descrita em PLAN.md;
- regras obrigatórias definidas em CONSTITUTION.md.
- execução da tarefa seguindo as TASK.md (tasks vão ter o nome da feature e vão ser mandadas como prompt) específica

As tasks operacionais servem como contexto direto para geração de código e documentação assistida. E elas devem guiar o agente, na construção, busca de contexto (no REQUIRIMENTS.md e no CONSTITUTION.md), não podendo se desviar muito do que foi pedido e tentar fazer algo aléM.
Os agentes DEVEM gerar um comentário final na conversa, explicando de forma concisa e resumida o que fizeram e como, de uma forma que os integrantes do grupo consigam passar o conteúdo pra frente de maneira que os diferentes agentes e sessões trabalhem juntos.

>Os agentes podem sugerir alterações nas SPECS, mas nunca mudar nada, as alterações devem ser feias apenas pelo Scrum master, se identificarem que é outra pessoa (desenvolvedor ou revisor) notifiquem que ele se comunique com o Scrum Master.
