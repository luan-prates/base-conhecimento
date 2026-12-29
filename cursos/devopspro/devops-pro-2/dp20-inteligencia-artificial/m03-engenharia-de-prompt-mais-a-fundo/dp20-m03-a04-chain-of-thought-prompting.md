---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Inteligência Artificial"
modulo: "Engenharia de Prompt Mais a Fundo"
aula: 4
titulo: "Chain-of-Thought Prompting"
duracao: "25:43"
status: transcrita
conteudo_id: 1289
video_id: "3a75068f-9d2b-4106-a1e4-061bb52b1184"
temas: []
---

# Chain-of-Thought Prompting

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Inteligência Artificial](../dp20-inteligencia-artificial.md) › [Engenharia de Prompt Mais a Fundo](dp20-m03-engenharia-de-prompt-mais-a-fundo.md)

← [One-Shot e Few-Shot Prompting](../m03-engenharia-de-prompt-mais-a-fundo/dp20-m03-a03-one-shot-e-few-shot-prompting.md) · [Tree of Thoughts (ToT)](../m03-engenharia-de-prompt-mais-a-fundo/dp20-m03-a05-tree-of-thoughts-tot.md) →

## Material complementar

### Resumo da aula

<https://devfullcycle.notion.site/ebd/24a1423c03888086b3edeaffee4635c3>

###### Analise de Aplicação

Nossa aplicação web recebeu um relatório de segurança indicando vulnerabilidade SQL Injection no endpoint `/api/users/search`. O endpoint aceita parâmetro 'query' via GET. O código atual usa concatenação de strings para montar a query SQL.

###### Análise de Vulnerabilidade de Segurança

**Prompt Padrão (Sem CoT)**

```markdown
Cenário: Nossa aplicação web recebeu um relatório de segurança indicando 
vulnerabilidade SQL Injection no endpoint /api/users/search. O endpoint aceita 
parâmetro 'query' via GET. O código atual usa concatenação de strings para 
montar a query SQL.

Esta vulnerabilidade é crítica? Recomende ações imediatas.
```

**Zero-shot Chain-of-Thought**

```
Cenário: Nossa aplicação web recebeu um relatório de segurança indicando 
vulnerabilidade SQL Injection no endpoint /api/users/search. O endpoint aceita 
parâmetro 'query' via GET. O código atual usa concatenação de strings para 
montar a query SQL.

Vamos analisar os riscos passo a passo:
1. Esta vulnerabilidade é crítica? 
2. Qual o impacto potencial?
3. Recomende ações imediatas
4. Como prevenir esse tipo de vulnerabilidade no futuro?
```

**Few-shot Chain-of-Thought**

```
Exemplo de análise de vulnerabilidade estruturada:

Cenário: Buffer overflow em função de login
Análise passo a passo:
1. Severidade: CRÍTICA - permite execução de código arbitrário
2. Impacto: Comprometimento total do sistema
3. Ação imediata: Desabilitar endpoint até correção
4. Prevenção: Code review obrigatório + testes automatizados

Agora analise este novo cenário seguindo a mesma estrutura:

Cenário: SQL Injection no endpoint /api/users/search. O endpoint aceita 
parâmetro 'query' via GET. Código usa concatenação de strings.

Análise passo a passo:
```

###### Troubleshooting de Kubernetes

Problema: Nosso cluster Kubernetes tem 5 nós worker, mas três pods críticos entraram em estado CrashLoopBackOff após a última atualização. Os logs mostram erro de conexão com PostgreSQL. O banco está em namespace separado e outros serviços acessam normalmente.

**❌ PROMPT 1: SEM CHAIN-OF-THOUGHT**

```markdown
Nosso cluster Kubernetes tem 5 nós worker, mas três pods críticos entraram em estado CrashLoopBackOff após a última atualização. Os logs mostram erro de conexão com PostgreSQL. O banco está em namespace separado e outros serviços acessam normalmente.

O que pode estar causando este problema e como resolver?
```

**🧠 PROMPT 2: ZERO-SHOT CHAIN-OF-THOUGHT**

```markdown
Nosso cluster Kubernetes tem 5 nós worker, mas três pods críticos entraram em estado CrashLoopBackOff após a última atualização. Os logs mostram erro de conexão com PostgreSQL. O banco está em namespace separado e outros serviços acessam normalmente.

Vamos analisar este problema passo a passo.
```

**🎯 PROMPT 3: FEW-SHOT CHAIN-OF-THOUGHT**

```markdown
Exemplo de troubleshooting Kubernetes estruturado:

**Problema:** Pods de frontend em CrashLoopBackOff após deploy
**Investigação passo a passo:**
1. **Estado dos pods:** `kubectl get pods -o wide` - todos pods em 1 nó específico
2. **Logs:** `kubectl logs pod-name` - erro de memória insuficiente  
3. **Recursos:** `kubectl describe node node-name` - nó com alta utilização
4. **Mudanças:** Verificar se resource limits foram alterados no deploy
5. **Solução:** Ajustar resource requests/limits e redistribuir pods

**Problema:** Service mesh falhando após upgrade
**Investigação passo a passo:**
1. **Conectividade:** Testar comunicação entre pods com `kubectl exec`
2. **Configuração:** Verificar mudanças nos ConfigMaps e Secrets
3. **Versioning:** Comparar versões do Istio antes/depois do upgrade
4. **Network policies:** Checar se políticas de rede bloquearam tráfego
5. **Solução:** Rollback do service mesh e upgrade incremental

---

Agora analise este novo problema seguindo a mesma estrutura metodológica:

Nosso cluster Kubernetes tem 5 nós worker, mas três pods críticos entraram em estado CrashLoopBackOff após a última atualização. Os logs mostram erro de conexão com PostgreSQL. O banco está em namespace separado e outros serviços acessam normalmente.

Vamos diagnosticar este problema sistematicamente passo a passo:

1. Primeiro, analise o estado atual dos pods e identifique padrões no CrashLoopBackOff
2. Em seguida, examine a conectividade de rede entre os namespaces e possíveis mudanças
3. Depois, investigue as configurações que mudaram na última atualização
4. Avalie por que outros serviços conseguem acessar o PostgreSQL normalmente
5. Por fim, proponha uma solução baseada nos achados da investigação

Para cada passo, explique seu raciocínio e os comandos que usaria para investigar.
```

###### Refatorando código

Problema: Analisar código para refatorar

Código

```python
import requests
import json
import time

class UserService:
    def __init__(self):
        self.users = []
        self.cache = {}
        
    def get_user(self, user_id):
        if user_id in self.cache:
            return self.cache[user_id]
            
        try:
            response = requests.get(f"https://api.users.com/users/{user_id}")
            if response.status_code == 200:
                user_data = json.loads(response.text)
                self.cache[user_id] = user_data
                return user_data
            else:
                return None
        except:
            return None
    
    def get_users_batch(self, user_ids):
        result = []
        for user_id in user_ids:
            user = self.get_user(user_id)
            if user:
                result.append(user)
            time.sleep(0.1)  # Rate limiting
        return result
    
    def update_user_status(self, user_id, status):
        user = self.get_user(user_id)
        if user:
            payload = {"status": status}
            response = requests.put(
                f"https://api.users.com/users/{user_id}", 
                data=json.dumps(payload),
                headers={"Content-Type": "application/json"}
            )
            if response.status_code == 200:
                # Invalidate cache
                if user_id in self.cache:
                    del self.cache[user_id]
                return True
        return False
    
    def validate_user_data(self, user_data):
        if not user_data.get("email"):
            return False
        if not user_data.get("name"):
            return False
        if len(user_data.get("name", "")) < 2:
            return False
        return True
```

**❌ PROMPT ZERO-SHOT**

```markdown
Contexto: Sou Tech Lead de uma startup de e-commerce. Este código UserService está causando problemas de performance e instabilidade em produção (timeouts, cache vazando memória, lentidão com +100 usuários simultâneos). 

Preciso de um plano de refatoração para resolver os problemas atuais e preparar para novas funcionalidades. Tenho 4 semanas para implementar.

Analise este código Python e identifique melhorias necessárias. Crie um plano de refatoração com prioridades.

[código acima]
```

**🧠 PROMPT CHAIN-OF-THOUGHT**

```markdown
Contexto: Sou Tech Lead de uma startup de e-commerce. Este código UserService está causando problemas de performance e instabilidade em produção:
- API lenta com +100 usuários simultâneos  
- Cache vazando memória
- Timeouts esporádicos
- Dificuldade para debuggar

Objetivo: Refatorar em 4 semanas para resolver problemas atuais e preparar para novas funcionalidades.

Ambiente: Aplicação escalável horizontalmente (3 instâncias), ~50k usuários ativos/dia, integração crítica com API externa.

Vamos examinar este código sistematicamente:

1. Primeiro, identifique problemas de design e arquitetura que causam os issues reportados
2. Em seguida, analise problemas de performance e memory leaks específicos
3. Depois, examine questões de segurança e tratamento de erros que afetam estabilidade
4. Avalie a observabilidade e capacidade de debugging do código atual
5. Identifique violações de princípios SOLID que dificultam manutenção
6. Por fim, crie um plano de refatoração de 4 semanas com sprints priorizados

Para cada passo, conecte os problemas identificados com os sintomas reportados em produção.

[código acima]
```

## Transcrição

**[00:00]** Agora, a parada vai começar a ficar mais interessante. Pô, Fabrício, quer dizer que agora que vai começar? Não. Dá pra fazer muita coisa com o que a gente viu, mas eu quero falar com você agora sobre o Chain of Thoughts. E por que ele é tão interessante? Porque o Chain of Thoughts, ele é utilizado sempre que eu quero criar um raciocínio profundo, uma reflexão com o meu LLM e com a minha inteligência artificial. Até agora, tudo que a gente fez até aqui, eu não pedi uma análise da IA, um raciocínio, não. Era instrução, tarefa ou então informação e ele retornava. Agora eu começo a ter aqui um processo de reasoning, de raciocínio. E com ele, eu defino uma análise passo a passo da tarefa e da resposta que eu quero que ele crie. Então, processos que dependem de uma reflexão ou de um processamento de informações, eu vou utilizar o Chain of Thoughts. Então, problemas matemáticos, quando eu tenho que fazer cálculo e múltiplas etapas de cálculo e raciocínio, eu vou utilizar ele. Análise de lógica, onde eu vou avaliar uma sequência de condições, troubleshooting. Troubleshooting, quando eu estou resolvendo um problema, o que nada mais é do que fazer uma análise profunda sobre um problema. Então, quando eu vou fazer o diagnóstico de um problema no meu sistema, no meu ambiente, e eu quero ir me auxiliando, provavelmente você vai utilizar o Chain of Thoughts ou os derivados que a gente vai ver mais na frente.

**[01:36]** cara, você vai utilizar ele muito no seu dia a dia no Fluxo DevOps. Mas não é só troubleshoot, não é só para fazer análise e reflexão. Quando eu preciso fazer uma tomada de decisão, processo que envolve múltiplos fatores ou critérios, eu posso colocar o Chain of Thoughts para avaliar e me dar uma informação final e até justificada. Posso falar, olha, analise aqui e me dê a sua resposta com justificativa. análise de incidentes, que acaba sendo muito parecido com o troubleshoot, mas você pode, por exemplo, fazer uma análise de logs, pegar os logs da sua aplicação, pegar as métricas da sua aplicação e do seu ambiente, falar para ele fazer... Falar não, né? Mas colocar a instrução para ele dizer o que está acontecendo, fazer uma análise profunda sobre o que está acontecendo para resolver um incidente. Então, utilizar essa técnica vai fazer com que você tenha um tempo menor de recuperação, então teu MTTR vai diminuir. Decisões arquiteturais, você está num processo de decisão de uma arquitetura. E quando a gente está definindo uma arquitetura de cloud, de software, não importa, eu preciso pegar os requisitos, fazer uma análise. Então entra aqui o Chain of Além disso, posso utilizar também para fazer review de código. Basicamente, qualquer tarefa, qualquer instrução que vai precisar de uma análise profunda, você vai utilizar o Chain of Thoughts. Mas é importante o seguinte, quando a gente trabalha com o Chain of Thoughts, eu tenho dois tipos diferentes.

**[03:12]** Eu tenho o Zero-Shot Chain of Thoughts, e aí o nome já lembra, já remete, o Zero-Shot é quando eu não tenho exemplo, então Zero-Shot Chain of Thoughts é quando eu dou a instrução para o meu LLM, para minha inteligência E só falo pra ele, olha, vamos analisar ou então vamos pensar passo a passo aqui, sem dar um modelo de raciocínio. Já quando eu utilizo o Fieldshot Chain of Thoughts, eu tô dando ali um exemplo estruturado, eu tô dando uma estrutura de raciocínio. Vamos ver isso melhor aqui agora na prática. Eu tenho aqui alguns exemplos para mostrar para você. Então deixa eu compartilhar aqui a minha tela. E agora a gente vai fazer aqui o seguinte. Até agora a gente utilizou aqui o Playground da OpenAI, mas eu vou mostrar aqui para você uma outra forma que você pode testar modelos de IA. Inclusive esse aqui é gratuito.

**[04:09]** Você não precisa nem ter cartão de crédito, nada disso. É claro que tem ali as suas limitações. Você não vai poder utilizar tanto quanto quando você tem ali um plano pago. Mas o que é isso aqui? Esse cara é o GitHub Models. um serviço do GitHub onde ele fornece modelos de IA para você utilizar aqui para testes e depois você pode implementar e ele, claro, que vai recomendar aqui o serviço do Azure para isso. Mas, basicamente, você entrando aqui em Marketplace Models, aqui nesse link aqui, que eu vou deixar disponível na plataforma, você consegue testar modelos de A, que você pode testar aqui, ó, vários, ó. Tem o GPT 4.1 Mini, tem o Nano, tem aqui o O, o O Mini, e por aí vai, né? Conforme vai saindo aí novos modelos, ele vai atualizando aqui também, ó. Tem Mistral, tem o Lama, tem aqui diversas opções. Vamos utilizar aqui o OpenAI.

**[05:12]** Vamos botar aqui o Nano para a gente ver aqui realmente a eficiência do prompt, mas é claro que se você colocar aqui o 4.1 ou colocar um outro LLM que já tem esse mecanismo de reasoning de forma natural, nativa, como por exemplo o DeepSeek também, ele é um modelo que já tem esse processo de reasoning, você vai acabar tendo aqui um resultado mais eficiente. Mas vamos trabalhar com o Nano porque aí a gente vai ver realmente a diferença de uma estrutura de prompt para outra. Aqui, como primeiro exemplo, eu vou fazer o seguinte. Eu tenho um cenário aqui, um cenário fictício, óbvio, que eu tenho aqui uma aplicação web que recebeu um relatório de segurança, indicando ali vulnerabilidades de SQL Injection em um determinado endpoint.

**[06:04]** E aí, eu preciso fazer essa análise. Então, eu vou fazer o seguinte. Eu tenho aqui um prompt que não utiliza o Chain of Thoughts. Prompt sim prompt. E eu vou colocar aqui, ó. Vamos lá. Colei aqui. E aí, olha só o cenário. Nossa aplicação web, ela recebeu um relatório de segurança indicando vulnerabilidade de SQL Injection no endpoint API User Search. O endpoint, ele aceita o parâmetro query via GET. Putz. Não é o ideal, né? Não precisa nem de IA para isso, mas vamos lá. E o código atual, ele usa concatenação de string para montar a query SQL. Essa vulnerabilidade é crítica? Recomende ações imediatas. Vamos lá, vamos rodar aqui e aí vamos ver o que ele vai fazer. Aqui, estou utilizando o modelo tradicional, o one-shot, ou melhor, o zero-shot prompt. Eu não botei nem exemplo aqui.

**[07:01]** E aí, o que ele está mostrando aqui? Sim, a vulnerabilidade de SQL Injection no Endpoint é considerada crítica, pois pode permitir atacantes executarem comandos SQL arbitrários e por aí vai. Aí vai dando aqui as ações que eu posso fazer, dá aqui uma lista e ele me dá um resumo. É uma vulnerabilidade crítica, de alta criticidade, de parará e aí eu tenho que ele me dá aqui as recomendações você vê que ele me deu uma resposta válida mas não é detalhada e eu não tenho aqui tanto insumo para poder trabalhar ele não fez uma análise aqui maior desse meu problema então agora vamos tentar aqui um exemplo utilizando o zero shot chain of thoughts então Então, aqui, eu vou trabalhar com Chain of Thoughts, mas eu vou colocar aqui para ele trabalhar baseado em um modelo de análise. Então, deixa eu tirar aqui, que eu acabei deixando aqui. Beleza, dessa forma aqui. Quase que eu soltei já um spoiler do outro.

**[08:07]** Mas vamos lá. Aqui eu botei a mesma coisa. Nossa aplicação web recebeu. Botei aqui o mesmo contexto. Eu falei, vamos analisar passo a passo e... E aí eu vou colocar aqui. Deixa eu pegar aqui o prompt. E aí eu vou botar aqui. Essa vulnerabilidade é crítica. Recomende ações imediatas. Ou seja, você vê que é muito parecido com o OneShot, ou melhor, com o ZeroShot. Só que aqui eu falei, vamos analisar os riscos passo a passo, ou seja, isso aqui já faz com que o modelo, com que a IA, ela faça aqui um processo de reasoning, ela faça aqui um raciocínio, ela vai criar aqui uma cadeia sequencial de pensamento, que é justamente a ideia do Chain of Thoughts. Então eu vou executar aqui e aí vamos ver o que ele vai fazer.

**[08:59]** Sim, a vulnerabilidade de SQL Injection no endpoint, fala aqui sobre o parâmetro e tal, e aí você vê aqui ó, ações imediatas recomendadas são interromper temporariamente o endpoint afetado para evitar exploração, remover ou limitar o uso de concatenação de strings na montagem de queries e por aí vai. Ou seja, ele me dá aqui algumas informações me deu aqui um pouquinho só a mais que o zero shot mas no caso aqui ele me deu aqui o potencial de risco e a questão da vulnerabilidade agora vamos fazer o seguinte eu vou matar esse cara e aí agora o que eu vou fazer aqui eu vou testar o fio short chain of thoughts e aí eu vou pegar aqui vou colar e aí olha só a diferença eu tenho aqui o mesmo cenário só que agora a análise de passo a passo eu dou aqui uma estrutura de raciocínio então eu defino quais são os pontos que ele vai fazer a análise, que ele vai fazer o reasoning ou o raciocínio. Ele vai verificar se a vulnerabilidade é crítica, qual o impacto, recomendar ações imediatas e como prevenir esse tipo de vulnerabilidade no futuro. Então percebe que Com o Zero Shot, eu vou botar só para ele fazer uma análise passo a passo. Eu não vou definir a cadeia de pensamento que ele vai fazer. Eu vou simplesmente deixar ele raciocinar. Eu só quero que ele raciocine. Aqui não. Aqui eu já estou falando, olha, eu quero que você raciocine, mas dessa forma, levantando esses tópicos, esses pontos.

**[10:43]** E aí, você vai ver que eu executando aqui, a resposta vai ser muito mais precisa em relação a que eu realmente preciso, que realmente eu quero. Então aqui, vamos analisar cuidadosamente o cenário. E aí fala, essa vulnerabilidade crítica. Sim, aí ele explica aqui a vulnerabilidade. Qual é o impacto em potencial? Ele fala, ó, infiltração de dados, modificação ou exclusão de dados, execução de comandos arbitrários e escala de privilégios. E por aí vai, vai falando aqui as ações imediatas e ele fala aqui também como prevenir. É claro que, de novo, eu vou testar aqui com você, mas é claro que eu mudando aqui o modelo, colocando um modelo com mais parâmetros, um modelo mais complexo, é claro que ele vai me dar aqui uma resposta melhor. Então aqui ó, mini, se eu colocar, eu estava usando nano, se eu botar aqui o mini, você vai ver que ele vai fazer aqui com que a resposta seja mais assertiva.

**[11:43]** Qual o potencial? Ele fala sobre roubos sensíveis, manipulação de dados. Nem tá fazendo tanta diferença aqui, tá vendo? Mais ou menos ali a mesma coisa. Então percebe até que é importante você fazer essa execução testando modelos diferentes, que aí você vai analisar qual que faz mais sentido você utilizar, levando em consideração o custo desse modelo em relação a resposta que ele dá. Vamos testar aqui o 4.1 também? Vamos lá, boto aqui, executo, esse aqui já tende a dar mais detalhes, a dar mais informações ou processar de uma forma mais rápida, inclusive agora ele fala sobre o OASP, ele dá aqui mais informações, já dá aqui um exemplo em código em Python. Eu nem pedi esse código em Python, mas enfim, ele fez. Então, você vê que é uma resposta mais detalhada. Essa aqui que eu preciso? Não. Poderia, por exemplo, aqui utilizar o nano. Seria uma resposta que atenderia às necessidades e seria aqui bem mais em conta. Seria mais barato aqui para utilizar.

**[12:57]** Outro ponto também, aqui foi um exemplo do Fieldshot Chain of Thoughts, onde eu coloco a cadeia de pensamento, ou eu posso colocar aqui, dessa forma, onde eu dou um exemplo da análise e aí eu coloco aqui um cenário. é Buffer com Workflow em função de Login. Eu estou dando um exemplo aqui de cenário e a análise passo a passo que eu fiz e aí depois eu coloco aqui ó, agora analise esse novo cenário seguindo a mesma estrutura. E aí eu boto aqui o cenário e boto analise passo a passo. Só que eu coloquei a análise passo a passo, mas defini aqui em cima um exemplo. Então ele vai trabalhar ali ó, com o exemplo que eu tinha passado antes. Então eu posso definir aqui o meu exemplo de raciocínio com um exemplo prático ou eu posso colocar ali a cadeia de pensamento. Posso definir aqui a cadeia de pensamento. Vamos ver aqui um outro cenário, que é bem legal também. Esse aqui você vai ver que vai ajudar bastante. Eu tenho aqui um cenário de troubleshoot em um cluster Kubernetes.

**[14:06]** Onde eu tenho aqui, deixa eu pegar aqui no cenário. Nosso cluster Kubernetes tem cinco worker nodes, mas três pods críticos entraram em estado de crash loop back-off após a última atualização. Então, putz, cara, isso daí é um cenário ruim. Se você conhece Kubernetes, é um cenário ruim. E aí fala, ó, os logs mostram erro de conexão com Postgre, parará, o banco está em namespace separado e outros serviços acessam normalmente. O que pode estar causando esse problema e como resolver. Se eu executar, eu estou dando um problema e eu estou pedindo para ele me ajudar a resolver. Só que eu não pedi para ele fazer uma análise, para ele fazer ali um raciocínio sobre o problema. E aí ele vai falar aqui as principais causas e aqui como resolver, utilizando aqui o One-Shot Prompt, ou melhor, o Zero-Shot Prompt. Agora, vamos fazer o seguinte, eu quero aqui uma análise mais detalhada. Eu quero que ele faça aqui um processo de reasoning. Então, eu vou vir aqui e aí eu vou botar passo a passo. Coloco aqui de novo.

**[15:16]** E aí ele vai fazer aqui a análise passo a passo. Confirmar o cenário geral. E aí ele coloca o cluster Kubernetes com cinco worker nodes, três pods críticos. E aí aqui, verificar detalhes dos pods afetados. Use o comando. E aí ele vai me dando um guia passo a passo do que fazer para conseguir resolver o meu problema. Verificar as configurações de conexão do pod, config maps, configuração de rede, confirmar a acessibilidade do banco de dados. E aí você vê que essa análise já é muito mais detalhada. Inclusive você vê que o retorno é muito maior. Ficou até mais claro aqui do que no exemplo anterior. Então, você vê aqui que ele vai me dando um passo a passo de análise. Agora, eu vou testar com um few-shot chain-of-thoughts. Agora, eu tenho aqui um exemplo de troubleshooting estruturado com Kubernetes. E aí, eu falo pods de front-ending crash Group back off. E aí ele vai fazendo aqui todo o passo a passo de análise. Estádio dos pods, log, recurso, mudança e solução. E aí agora eu botei aqui um outro problema. Service mesh falhando após upgrade. Aí eu boto conectividade, configuração, versão, network policy e a solução. Agora eu peço para, baseado nesses exemplos aqui, ele faça a mesma análise.

**[16:46]** cluster kubernetes nesse contexto e aqui eu falo pra ele diagnosticar o problema de forma sistemática passo a passo e aí eu falo faz esses passos aqui ou seja eu dei o exemplo ou melhor os exemplos e dei aqui também a estrutura de raciocínio para ele fazer o diagnóstico. Executo aqui, você vai ver que o exemplo, ou melhor, a resposta dele aqui vai ser muito mais detalhada. Raciocínio, vai me mostrar aqui a execução. Segue aqui no vídeo mas também executa aí no seu ambiente. Eu vou deixar esses prompts disponíveis para você. Então, testa aí, utilizando aqui o GitHub Marketplace de modelos. Você pode utilizar o OpenAI, pode utilizar o Antropic também, sem problema nenhum, mas você vai ver aqui o resultado. Ele é muito mais detalhado, ele é muito mais eficiente.

**[17:43]** Agora, para a gente encerrar aqui, porque eu quero que você veja os exemplos, eu vou fazer o seguinte. Eu tenho aqui um código, e aí eu vou colocar aqui primeiro o prompt. Sou tech lead de uma startup de e-commerce. Esse código user service está causando problemas de performance, instabilidade e por aí vai. E aí eu estou falando aqui o cenário, qual é o problema, E aí, aqui eu tenho o código. Tudo isso vai estar disponível aí pra você. Então, vou colocar aqui o código, certo? E aí, eu vou pedir pra ele fazer aqui uma análise desse código. E aí, eu tenho aqui o código e ele vai falando, ó, diagnóstico rápido. Uso de cache na instância, plano de refatoração. E ele vai me dando aqui, ó, o que eu devo fazer pra melhorar esse meu código. Prioridade média. Ele vai me dando, inclusive, por prioridade.

**[18:37]** é bem legal mostra aqui uma tabelinha bem bacana certo então esse aqui eu coloquei utilizando o zero shot nem coloquei aqui cadeia de pensamento não coloquei nem aqui o chain of thoughts agora eu vou fazer aqui o seguinte eu vou botar o mesmo exemplo certo aqui só que aqui ó Junto com o código, eu coloco aqui um exemplo, o contexto, peço pra ele colocar aqui um exemplo, e eu boto pra ele examinar o código sistematicamente. E aí eu coloco todo o passo a passo que ele deve analisar. para cada passo conecte os problemas identificados com os sintomas reportados em produção. Então você vê que aqui eu defini uma cadeia de raciocínio, eu coloquei inclusive os tópicos que eu quero que ele raciocine, e aí ele vai me dar aqui a resposta. Problemas de design de arquitetura, cache simples sem política de expiração ou limite, ele vai detalhando aqui para mim. Então percebe a diferença que faz quando você trabalha com simplesmente o zero shot, ou one shot, ou few shot, e quando você trabalha com o chain of thoughts atrelado, quando você tem essa cadeia de raciocínio, quando você tem essa cadeia de pensamento.

**[20:00]** Agora, você vai utilizar o Chain of Thoughts em todas as situações? Você vai utilizar ele aqui em todos os cenários? Claro que não, porque senão você vai perder eficiência no seu prompt. Como assim, Felps? Já vou explicar. Mas casos que você vai utilizar aqui o Chain of Thoughts, análise de log, criação de documentação. Olha só que legal. Você cria um prompt para analisar o teu código ou para pegar baseado nos requisitos que você passou ali no projeto, criar a documentação. Você cria uma cadeia de raciocínio e cria uma documentação. Iradíssimo você fazer isso. Você cria o reasoning, você cria o processo de raciocínio e ele cria a documentação para você.

**[20:50]** e vai por mim, vai ser muito melhor do que você fazendo ali sozinho. Então o processo de debug e levantamento de requisitos. Esses são aqui alguns exemplos. Agora, para você utilizar da maneira correta, não é simplesmente colocar ali passo a passo, colocar ali qualquer tópico para ele raciocinar. Não, tem algumas boas práticas para isso. Então a primeira coisa, você precisa utilizar frases de trigger, frases de disparo bem claras, para você deixar claro para o modelo que você quer que ele faça esse processo de raciocínio. Então você vai definir isso no prompt, falando, vamos pensar passo a passo, vamos analisar isso etapa por etapa. E se você quiser deixar ali a lógica de raciocínio, logo abaixo você vai colocar, passo 1, analisar tal coisa, passo 2, analisar outra coisa.

**[21:45]** ou você pode colocar ali as análises linha a linha. Mas é importante você deixar esse trigger, você deixar esse gatilho bem definido. Boa prática, como eu disse aqui, estruturar o raciocínio. Você precisa, caso você queira dar um direcionamento, enumerar o passo a passo, enumerar o raciocínio. Quando você simplesmente coloca passo a passo, ele vai fazer ali do jeito que ele quiser. Então, você tem que tomar cuidado em relação a isso, porque ser específico, muitas vezes, vai ajudar você também a ter um melhor resultado. Outro ponto importante é você validar cada etapa. Você colocou lá, analise passo a passo. Quando ele te der a resposta, analisa realmente, verifica e valida cada etapa de raciocínio para ver se está coerente com o que você quer.

**[22:35]** Então você colocou lá passo a passo, ele te deu uma cadeia de raciocínio que não bate com o que você quer. Talvez seja melhor você estruturar o raciocínio e colocar ali exatamente o que você precisa, exatamente o que você quer que ele raciocine. E é interessante também você combinar com outras técnicas, como você viu aqui comigo. utilizando o OneShot, o FeelShot e outras que a gente vai ver aqui também. Agora, como eu já disse, você vai utilizar isso aqui em tudo, você... Putz, agora... Fabrício, caguei aqui pro ZeroShot ou pro OneShot ou FeelShot e vou utilizar agora só Chain of Thoughts. Não faça isso. Por quê? Porque ele tem algumas limitações. Primeira coisa, você já deve ter percebido aqui. Consumo de token. Cara, tanto para criar o prompt, quanto também a resposta do prompt, ela tem ali muito mais tokens utilizados. No input, porque eu estou colocando a cadeia de pensamento. Provavelmente eu vou colocar exemplo. Vou colocar ali os tópicos que eu quero que ele raciocine. Tudo isso consome token.

**[23:41]** E como eu falo para ele, para ele fazer o raciocínio passo a passo, brother, ele vai consumir mais token, porque ele vai detalhar cada tópico de raciocínio. Inclusive, por isso que é bom você colocar muitas vezes bem explícito o que você quer que ele raciocine. Para ele não raciocinar de forma livre, e acabar, não alucinando, mas fazendo análises exageradas, gastando muito tempo com análise, porque não foi determinado ali exatamente o que você quer que seja analisado. Acaba que isso pode te ajudar a gastar menos tokens. Além disso, tempo de resposta. Como ele está fazendo um processo de reasoning, ele vai demorar mais tempo. Então, é importante você tomar cuidado com isso. E aí, putz, vale a pena você pegar aqui o Chain of Thoughts para tarefas muito simples, para respostas que o modelo é bem alimentado? Vale a pena você utilizar o Chain of Thoughts? Provavelmente não. Então, por isso que você não vai utilizar em todos os cenários. Complexidades desnecessárias, você não precisa utilizar o Chain of Thoughts. Elementos simples, coloca lá um one shot ou few shot e está tudo certo. Então, esses são pontos importantes para você ter. Outra coisa, você precisa ter uma organização do seu prompt. Você precisa ter bem estruturado exatamente o que você quer. Não é simplesmente colocar muitas das vezes o passo a passo e ele vai fazer o que você exatamente quer. Então, é importante você inclusive ter conhecimento sobre o que deve ser analisado, como deve ser analisado para dar

**[25:22]** a instrução correta. Mas vai por mim, cara. Você vai utilizar muito o Chain of Thoughts, então é importante você praticar. Então, pratica aí. Entra lá no Playground, entra no GitHub Models e pratica para a gente ir para o Tree of Thoughts, que esse também é muito irado, mas pratica primeiro aí o Chain of Thoughts.

---

← [One-Shot e Few-Shot Prompting](../m03-engenharia-de-prompt-mais-a-fundo/dp20-m03-a03-one-shot-e-few-shot-prompting.md) · [Tree of Thoughts (ToT)](../m03-engenharia-de-prompt-mais-a-fundo/dp20-m03-a05-tree-of-thoughts-tot.md) →
