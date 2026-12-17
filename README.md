# 🛡️ Detecção de Ataques de Força Bruta com Kali Linux

## 📋 Descrição do Projeto

Projeto educacional de segurança da informação voltado ao
estudo de ataques de força bruta, identificação de tentativas
suspeitas de autenticação e medidas de prevenção.

O projeto utiliza dados simulados para analisar padrões de
autenticação nos serviços FTP, aplicações web e SMB.

## 🎯 Objetivos

- Compreender o funcionamento de ataques de força bruta.
- Estudar o conceito de Password Spraying.
- Identificar padrões suspeitos de autenticação.
- Desenvolver conhecimentos em análise de logs.
- Conhecer medidas de prevenção contra ataques de credenciais.

## 🛠️ Tecnologias e ferramentas

| Ferramenta | Finalidade |
|---|---|
| Kali Linux | Ambiente de estudos em segurança |
| VirtualBox | Virtualização de sistemas |
| Metasploitable 2 | Ambiente vulnerável de referência |
| Medusa | Ferramenta estudada conceitualmente |
| DVWA | Aplicação web vulnerável de referência |
| Python | Análise de eventos simulados |

## 🖥️ Ambiente de laboratório proposto

O ambiente planejado utiliza duas máquinas virtuais
conectadas por uma rede Host-only no VirtualBox.

- Máquina 1: Kali Linux.
- Máquina 2: Metasploitable 2.
- Rede: Host-only.
- Objetivo: manter o laboratório separado da rede externa.

## 🔍 Cenários estudados

### 1. Força bruta em FTP

Análise de múltiplas tentativas de autenticação com
falha direcionadas à mesma conta.

### 2. Autenticação web — DVWA

Identificação de tentativas repetidas de login em uma
aplicação web vulnerável.

### 3. Password Spraying — SMB

Análise de falhas de autenticação distribuídas entre
diferentes contas de usuários.

## 📊 Resultados da simulação

| Indicador | Resultado |
|---|---:|
| Eventos simulados | 15 |
| Alertas identificados | 4 |
| Testes automatizados | 4 |
| Testes aprovados | 4 |

## 🔐 Medidas de prevenção

- Utilizar senhas fortes e exclusivas.
- Implementar autenticação multifator (MFA).
- Limitar tentativas de autenticação.
- Monitorar registros de acesso.
- Desativar serviços desnecessários.
- Manter os sistemas atualizados.
- Restringir acessos por meio de firewall.
- Substituir protocolos inseguros por alternativas seguras.

## 📚 Aprendizados

O estudo demonstra a importância do monitoramento
de eventos de autenticação e da implementação de
controles de segurança para proteção de credenciais.

## ⚠️ Considerações éticas

Este projeto possui finalidade exclusivamente educacional.

Os resultados apresentados foram obtidos com dados
sintéticos e análise offline em Python. Não foram
executados ataques reais com Medusa nem realizados
testes nas máquinas virtuais.

## 👩‍💻 Autora

GitHub: [eveboaventura](https://github.com/eveboaventura)
