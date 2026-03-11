# Manual de Utilização e Boas Práticas (SGM)

Este documento destina-se aos líderes de manutenção, PCM (Planejamento e Controle da Manutenção) e pessoal de chão de fábrica. 

O Sistema de Gestão de Manutenção (SGM) foi desenhado de modo a facilitar, através de regras claras para o usuário na ponta da linha de montagem, a coleta de dados de Confiabilidade (MTBF e MTTR). 

## 1. Regra de Ouro: Padrão na Entrada de Dados
O sistema depende da precisão da captura dos horários das falhas na Ordem de Serviço (OS). 
Sempre que uma Máquina quebrar, a OS tipo `CORRETIVA` deve ser aberta no exato momento, pois o sistema dispara o **Start de Downtime** automaticamente no cadastro e o **End de Downtime** ao encerrar a Ordem de Serviço.

### Como funciona hoje (MVP via API / Swagger)?

Acesse o sistema abrindo seu painel no modelo "Swagger" (Painel do Administrador) pelo endereço de rede fornecido (Exemplo: `http://192.168.0.x:8000/docs`).

No painel, você opera por abas que representam as ações do chão de fábrica:

## 2. Ações do Dia a Dia

### A. O Operador Relatou uma Máquina Parada (Quebra Repentina)
1. Vá até a seção **Work Orders** no Swagger.
2. Clique na rota de inclusão: `POST /api/v1/work-orders/` e em "Try it out".
3. Insira:
   - `asset_id`: Informe o número (ID) da máquina.
   - `type`: Escreva `"CORRETIVA"`.
   - `description`: Breve relato (ex: "Motor cheirando a queimado").
   - `estimated_hours`: Quantas horas estimadas o planejador espera para o conserto (ex: `2.5`).
4. Clique em "Execute". 
**Resultado:** O sistema anota a hora exata da quebra e o Status do Equipamento no Dashboard muda de verde ("Em operação") para vermelho ("Parado").

### B. Atribuindo a Equipe e o Material
Quando o técnico começar o trabalho, você precisa registrar custos.
- **Hora/Homem:** Vá em `PUT /api/v1/work-orders/{wo_id}/assign-technician`. Informe a OS e o Id do mecânico/eletricista, colocando a quantia de `hours_worked`.
- O custo do técnico será associado automaticamente na hora de fechar a métrica de custos para o Centro de Custo daquela máquina.

### C. Encerrando o Conserto (A Máquina Voltou a Produzir)
Assim que a máquina é liberada para a produção:
1. Volte na sessão **Work Orders**.
2. Vá em `PUT /api/v1/work-orders/{wo_id}/close`.
3. Informe seu número de OS.
4. Escreva uma *MUITO IMPORTANTE* `root_cause` (Causa Raiz). Exemplo: "Troca do rolamento e alinhamento do eixo". 
5. Clique em Execute. 
**Resultado:** O tempo que a máquina ficou inoperante é salvo, o cronômetro do MTTR é finalizado e o Dashboard acende a luz verde indicando que ela voltou a operar. 

## 3. Gestão: Conferindo os KPIs (Painel do Gerente)
Toda sexta-feira (ou em D-1), o Setor de Engenharia de Manutenção acompanha os indicadores:

1. Vá à sessão **Assets & Dashboard**.
2. Clique em `GET /api/v1/assets/dashboard`.
3. Clique "Execute".

A API responderá com cada máquina da base, informando automaticamente em tempo real a *Disponibilidade %* ("availability_ratio"), a média de tempo de vida livre de falhas ("mtbf_hours") e a média de atrasos de reparo ("mttr_hours"). 

Acompanhe as métricas contra a meta da planta anual. Se um item possui `availability_ratio` abaixo de `0.85` (ou 85%), agende revisões na estratégia do plano preventivo daquela máquina analisando o Histórico de Falhas.
