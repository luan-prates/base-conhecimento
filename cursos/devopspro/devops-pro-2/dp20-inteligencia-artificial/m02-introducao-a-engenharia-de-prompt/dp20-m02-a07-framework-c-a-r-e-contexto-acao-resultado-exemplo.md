---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Inteligência Artificial"
modulo: "Introdução a Engenharia de Prompt"
aula: 7
titulo: "Framework C-A-R-E (Contexto, Ação, Resultado, Exemplo)"
duracao: "07:28"
status: transcrita
conteudo_id: 1266
video_id: "51c5f6b2-e6ee-4a67-8102-7e2862c52b28"
temas: []
---

# Framework C-A-R-E (Contexto, Ação, Resultado, Exemplo)

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Inteligência Artificial](../dp20-inteligencia-artificial.md) › [Introdução a Engenharia de Prompt](dp20-m02-introducao-a-engenharia-de-prompt.md)

← [Framework B-A-B Before-After-Bridge (Antes, Depois, Ponte)](../m02-introducao-a-engenharia-de-prompt/dp20-m02-a06-framework-b-a-b-before-after-bridge-antes-depois.md) · [Framework R-I-S-E (Papel, Entrada, Etapas, Expectativa)](../m02-introducao-a-engenharia-de-prompt/dp20-m02-a08-framework-r-i-s-e-papel-entrada-etapas-expectativa.md) →

## Conteúdo

#### ❌ Forma Errada

```
Preciso de ajuda com Kubernetes
```

#### ✅ Forma Certa

```
**Contexto**: Sou DevOps Engineer em uma empresa de logística. Temos 12 aplicações rodando em VMs tradicionais, com picos de demanda imprevisíveis e custos de infraestrutura crescendo 30% ao mês.

**Ação**: Elabore um plano de migração para Kubernetes explicando: cronograma realista, riscos envolvidos, equipe necessária, e como mensurar o sucesso da transição.

**Resultado**: Quero uma roadmap detalhada que posso apresentar para o CTO, incluindo estimativas de redução de custos e melhoria de performance.

**Exemplo**: Como empresas do mesmo porte (100-500 funcionários) fizeram essa transição com sucesso, incluindo lições aprendidas e armadilhas a evitar.
```

## Transcrição

**[00:00]** Agora, vamos falar sobre o Framework Care. O Framework Care é formado por contexto, ação, resultado e exemplo. Esse Framework tem como objetivo dar mais ênfase em fornecer contexto, ou seja, aqui eu quero enriquecer o contexto. Então, eu vou especificar ações muito mais detalhadas, eu vou dar mais informações sobre o meu objetivo, eu vou antecipar resultados e aqui eu também vou trabalhar com exemplos. Tudo isso para dar muito mais clareza aqui no que eu quero. Então, quando é que você vai utilizar ele? Quando você precisa de uma contextualização rica, você precisa enriquecer as informações e as referências para obter o resultado final.

**[00:53]** E aí a estrutura que você vai utilizar aqui é, primeiro, colocar o contexto ou o context, onde você vai fornecer todo o plano de fundo e as circunstâncias do que você quer. Isso vai te ajudar a fazer com que a IA entenda a situação e gere a resposta de uma forma mais precisa e contextualizada. Depois, você vai colocar a ação, a action, que vai definir as ações que a IA vai realizar com as instruções que você deu. E tudo isso você vai colocar de forma guiada para que ele faça tudo no máximo de contexto. Depois, você vai definir o resultado. Você vai colocar os benefícios que você quer, o que você está querendo ali, o que deve ser avaliado para dizer que o resultado, o retorno é realmente o que você está esperando, que o objetivo foi alcançado.

**[01:44]** Depois, por último, você vai ter um exemplo. Você vai colocar ali um exemplo do que você quer como retorno. Então, por exemplo, digamos que aqui eu queira criar um artigo. Eu vou criar ali um artigo e aqui eu vou definir muito bem claro no contexto qual é o objetivo do artigo, sobre o que eu quero falar, qual é a estrutura do arquivo, quais os tópicos, os subtópicos e por aí vai. A ação que vai ser a criação do artigo. E aí você vai colocar ali provavelmente o público que você quer, o tom da conversa. O tom, na verdade, você vai colocar mais no resultado. Mas você pode colocar ali o público que você quer atingir, o objetivo daquele artigo, se é criar seguidores, se é vender um produto, enfim. E aí o resultado você pode colocar o tom da escrita, você pode colocar ali a quantidade de linhas, quantidade de parágrafos, você vai deixar muito bem claro o resultado que você espera. E aí, o exemplo, você vai colocar um exemplo de um artigo que ele pode utilizar como base, não necessariamente sobre o assunto que você colocou, pode ser um outro assunto, mas ele vai entender ali a forma que se escreve, a forma que você está falando e por aí vai.

**[03:07]** Então, essa estrutura, ela é muito voltada para contexto. Quando você quer algo estruturado de uma forma muito fiel e seguindo ali exatamente um contexto definido. E aí o exemplo entra para botar cereja no bolo que você vai dar um uma estrutura um mapa sobre como você quer o resultado então vamos ver na prática aqui ó vamos lá eu vou abrir aqui de novo o meu pront e agora eu vou pegar aqui o exemplo. De novo, vou botar aqui um exemplo porcão. Preciso de ajuda com o Kubernetes. Coloco aqui, ele vai criar pra mim. Ah, eu quero ajuda e tal. E aí você vê que ele bota pouca coisa porque eu não dei nenhuma clareza. Agora, eu vou fazer o seguinte. Eu vou vir aqui e vamos ver aqui o nosso prompt.

**[04:04]** Contexto. Sou um engenheiro DevOps em uma empresa Eu vou vir aqui e vamos ver aqui o nosso prompt. Ó, contexto. Sou um engenheiro DevOps em uma empresa de logística. Então, cara, olha só como é que é a parada. Eu não dei só a role de, ah, seja um engenheiro DevOps ou algo desse tipo. Não. Fando, eu sou um engenheiro DevOps em uma empresa de logística. Então, eu estou falando aqui meu cargo e também estou falando o setor que eu trabalho. E aí, temos 12 aplicações rodando em VMs tradicionais, com picos de demanda imprevisíveis e custos de infraestrutura crescendo 30% ao mês. Cara, olha o quanto esse contexto é rico, a quantidade de informações que eu dei aqui. E aí, ação. Elabore um plano de migração para a Kubernetes explicando cronograma realista, riscos envolvidos, equipe necessária e como mensurar o sucesso da transição.

**[04:58]** Resultado. Quero um roadmap detalhado que posso apresentar para o CTO, incluindo estimativas de redução de custos e melhorias. E aqui ele dá um exemplo, um tipo de exemplo que ele quer. Aqui eu não estou nem colocando um exemplo que eu faria, mas aqui, beleza, também entra. Como empresas do mesmo porte, de 100 a 500 funcionários, fizeram essa transição com sucesso, incluindo missções aprendidas e armadilhas a evitar. Então, eu dou um exemplo bem claro de como eu quero esse retorno. Certo? Então, pego aqui, vamos lá, e aí eu vou colocar esse cara aqui. Vamos lá e vamos ver ele criar. Claro, aí ele diz ali, vamos fazer aqui e tal.

**[05:46]** Segue aqui um roadmap e ele fala, migração para o Kubernetes, roadmap e plano estratégico. Contexto atual, 12 aplicações rodando em VMs com pico de demanda imprevisível. E aí aqui é tudo que eu coloquei. Objetivos de migração, reduzir custos, escalabilidade, observabilidade e governança. Time recomendado para migração, projeto líder. DevOps SRE, coordenação e arquitetura. Dois engenheiros DevOps, dois desenvolvedores back-end. Um QA e aqui um apoio de segurança. Inclusive ele bota aqui, parcial. E dá uma dica, o investimento do time de desenvolvimento desde o início maximiza a criação de manifestos e health checks adequados. É o que eu sempre falo. Se você está trabalhando com DevOps, você tem que ter a integração de infraestrutura e desenvolvimento.

**[06:34]** E sim, quem trabalha com desenvolvimento precisa entender de Kubernetes. Então, cara, é uma própria sugestão aqui da inteligência artificial. E aí aqui, ele dá um roadmap. Eu não vou conferir aqui, é claro que a gente precisa conferir o que a IA está inserindo, mas ele fala aqui sobre os riscos e as ações que podem ser feitas para mitigar e como mensurar o sucesso. Redução de custos recorrentes de infraestrutura, tempo de provisionamento, SLA de disponibilidade e por aí vai. Então, pega aí o prompt, ele vai estar disponível para vocês, tanto a forma errada quanto a correta. Faz o teste e faz aí também os seus testes. Cria aí os seus prompts. Utiliza esse que eu usei de exemplo da criação de artigo.

**[07:22]** Faz um teste com esse, estrutura, testa e vê como é que ele

---

← [Framework B-A-B Before-After-Bridge (Antes, Depois, Ponte)](../m02-introducao-a-engenharia-de-prompt/dp20-m02-a06-framework-b-a-b-before-after-bridge-antes-depois.md) · [Framework R-I-S-E (Papel, Entrada, Etapas, Expectativa)](../m02-introducao-a-engenharia-de-prompt/dp20-m02-a08-framework-r-i-s-e-papel-entrada-etapas-expectativa.md) →
