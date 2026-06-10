# 🤖 AURA Sentinel — IA & Chatbot

<p align="center">
  <strong>Chatbot inteligente do projeto AURA, integrado com Watson Assistant, Node-RED, Telegram, Speech to Text e Text to Speech.</strong>
</p>

<p align="center">
  <img alt="IBM Watson" src="https://img.shields.io/badge/IBM%20Watson-Assistant-0062FF?style=for-the-badge">
  <img alt="Node-RED" src="https://img.shields.io/badge/Node--RED-Integração-BB1E10?style=for-the-badge">
  <img alt="Telegram" src="https://img.shields.io/badge/Telegram-Bot-26A5E4?style=for-the-badge">
  <img alt="STT" src="https://img.shields.io/badge/Speech--to--Text-Voz%20para%20Texto-4DE6FF?style=for-the-badge">
  <img alt="TTS" src="https://img.shields.io/badge/Text--to--Speech-Texto%20para%20Voz-7D5FFF?style=for-the-badge">
</p>

---

## 📌 Visão Geral

O **AURA Sentinel** é o assistente conversacional do projeto **AURA**, desenvolvido para simular o apoio inteligente a missões espaciais e ambientes extremos.

O chatbot permite que o usuário consulte informações simuladas sobre:

* status da tripulação;
* status individual dos tripulantes;
* métricas biométricas;
* métricas ambientais;
* alertas ativos;
* protocolos recomendados;
* relatórios da missão;
* funcionamento do projeto AURA.

A solução utiliza o **IBM Watson Assistant** como núcleo conversacional e o **Node-RED** como camada de integração entre Telegram, Speech to Text e Text to Speech.

> Todos os dados utilizados são simulados para fins acadêmicos. O AURA Sentinel não realiza diagnóstico médico, não substitui profissionais de saúde e não controla sistemas reais de habitat.

---

## 🎯 Objetivo

O objetivo desta etapa da disciplina **Artificial Intelligence & Chatbot** foi criar um chatbot funcional com integração prática entre texto, voz e mensageria.

O fluxo permite que o usuário interaja com o AURA Sentinel de duas formas:

```text
Texto no Telegram → Node-RED → Watson Assistant → Telegram
```

```text
Áudio no Telegram → Speech to Text → Watson Assistant → Text to Speech → Telegram
```

---

## 🧠 Watson Assistant

O **IBM Watson Assistant** é responsável por interpretar as mensagens do usuário, identificar intenções, reconhecer entidades e retornar respostas simuladas do projeto AURA.

No projeto, ele foi configurado para responder perguntas como:

```text
O que é o AURA?
Como está a tripulação?
Como está a Sofia?
Existem alertas ativos?
Gere um relatório da missão.
O AURA faz diagnóstico médico?
```

O assistente também utiliza respostas de fallback para quando não consegue compreender a solicitação do usuário.

---

## 🔴 Node-RED

O **Node-RED** funciona como a ponte entre os serviços utilizados no projeto.

Ele recebe mensagens do Telegram, identifica o tipo de entrada e encaminha a informação para o serviço correto.

### Funções principais do fluxo

* receber mensagens do Telegram;
* identificar se a entrada é texto ou áudio;
* enviar mensagens de texto ao Watson Assistant;
* enviar áudio ao Speech to Text;
* transformar áudio em texto;
* enviar a transcrição ao Watson Assistant;
* receber a resposta do Watson;
* enviar resposta textual ao Telegram;
* converter a resposta em áudio com Text to Speech;
* enviar o áudio gerado ao Telegram.

### Estrutura resumida

```text
Telegram Receiver
↓
Switch: tipo da mensagem
├── Texto → Watson Assistant
└── Voz → Speech to Text → Watson Assistant
↓
Preparar resposta
↓
Telegram Sender
↓
Text to Speech
↓
Enviar áudio ao Telegram
```

---

## 📲 Telegram Bot

O Telegram foi utilizado como canal externo de comunicação com o AURA Sentinel.

Por meio do bot, o usuário pode:

* enviar mensagens de texto;
* enviar mensagens de voz;
* receber respostas em texto;
* receber respostas em áudio;
* interagir com botões de resposta, quando disponíveis.

O fluxo utiliza o modo **polling**, ou seja, o Node-RED consulta o Telegram periodicamente para verificar se há novas mensagens. Dessa forma, não é necessário configurar webhook ou URL pública para a demonstração local.

---

## 🎙️ Speech to Text

O **IBM Speech to Text** é utilizado para converter o áudio enviado pelo Telegram em texto.

Quando o usuário envia uma mensagem de voz, o Node-RED encaminha o áudio para o serviço de STT, que realiza a transcrição em português do Brasil.

Configuração utilizada:

```text
Idioma: pt-BR
Modelo: BroadbandModel
Finalidade: converter áudio em texto para envio ao Watson Assistant
```

Exemplo de teste:

```text
Áudio enviado: "Como está a tripulação?"
Transcrição enviada ao Watson: Como está a tripulação?
```

---

## 🔊 Text to Speech

O **IBM Text to Speech** é utilizado para converter a resposta textual do Watson Assistant em áudio.

Após o Watson gerar uma resposta, o Node-RED envia esse texto para o TTS, que cria um arquivo de áudio e o devolve ao Telegram.

Configuração utilizada:

```text
Idioma: pt-BR
Voz: pt-BR_IsabelaV3Voice
Formato: audio/wav
Finalidade: transformar resposta textual em resposta falada
```

---

## 🛠️ Tecnologias Utilizadas

| Tecnologia           | Função                                             |
| -------------------- | -------------------------------------------------- |
| IBM Watson Assistant | Interpretação das mensagens e respostas do chatbot |
| IBM Speech to Text   | Conversão de áudio em texto                        |
| IBM Text to Speech   | Conversão de texto em áudio                        |
| Node-RED             | Integração entre os serviços                       |
| Telegram Bot         | Canal de comunicação com o usuário                 |
| JavaScript           | Tratamento de mensagens nos nós function           |
| JSON                 | Exportação e importação do fluxo                   |

---

## ▶️ Como Executar

1. Abrir o **Node-RED**.
2. Importar o arquivo JSON do fluxo.
3. Conferir se os nós de Telegram, Watson Assistant, Speech to Text e Text to Speech estão configurados.
4. Clicar em **Deploy**.
5. Abrir o bot do Telegram.
6. Enviar uma mensagem de teste.

Exemplos de teste:

```text
O que é o AURA?
Como está a tripulação?
Como está a Sofia?
Existem alertas ativos?
Gere um relatório da missão.
```

Para testar voz, envie um áudio dizendo:

```text
Como está a tripulação?
```

---

## ✅ Checklist de Funcionamento

| Item                           | Status |
| ------------------------------ | ------ |
| Bot do Telegram criado         | ✅      |
| Node-RED importado             | ✅      |
| Watson Assistant conectado     | ✅      |
| Speech to Text configurado     | ✅      |
| Text to Speech configurado     | ✅      |
| Mensagens de texto funcionando | ✅      |
| Mensagens de áudio funcionando | ✅      |
| Resposta textual no Telegram   | ✅      |
| Resposta em áudio no Telegram  | ✅      |
| Testes com perguntas do AURA   | ✅      |

---

## ⚠️ Segurança

O fluxo utiliza credenciais de serviços IBM e token do Telegram. Por isso:

* não publicar o JSON com chaves reais no GitHub;
* não mostrar API Keys em prints;
* não gravar vídeo com telas de credenciais abertas;
* não compartilhar token do BotFather;
* gerar novas chaves caso alguma seja exposta;
* manter credenciais apenas em ambiente local ou arquivo protegido.

---

## 🧪 Roteiro de Demonstração

Durante a apresentação, recomenda-se demonstrar:

```text
1. Mensagem de texto no Telegram.
2. Resposta do AURA Sentinel.
3. Envio de áudio pelo Telegram.
4. Transcrição pelo Speech to Text.
5. Resposta do Watson Assistant.
6. Conversão da resposta em áudio pelo Text to Speech.
7. Retorno do áudio ao Telegram.
```

Perguntas sugeridas:

```text
O que é o AURA?
Como está a tripulação?
Como está a Sofia?
Existem alertas ativos?
Qual protocolo devo aplicar?
Gere um relatório da missão.
```

---

## 🚀 Conclusão

O fluxo de **IA & Chatbot** do AURA Sentinel demonstra a integração entre chatbot, mensageria e recursos de voz.

Com o uso do **Watson Assistant**, o sistema interpreta perguntas e gera respostas simuladas sobre a missão AURA. Com o **Node-RED**, a comunicação entre Telegram, STT e TTS é organizada de forma visual e funcional. Com **Speech to Text** e **Text to Speech**, o chatbot passa a permitir interação por voz, tornando a experiência mais completa para a demonstração acadêmica.

O resultado é um assistente conversacional funcional, alinhado ao projeto AURA e preparado para demonstrar integração prática entre inteligência artificial, automação e interfaces conversacionais.
