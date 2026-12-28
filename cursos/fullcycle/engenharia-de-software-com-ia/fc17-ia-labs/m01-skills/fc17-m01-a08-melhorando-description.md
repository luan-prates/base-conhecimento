---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "IA Labs"
modulo: "Skills"
aula: 8
titulo: "Melhorando description"
duracao: "07:49"
status: transcrita
conteudo_id: 18273
video_id: "d4551f88-ee82-40d7-b1e3-aabbf49a4b3e"
temas: []
---

# Melhorando description

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [IA Labs](../fc17-ia-labs.md) › [Skills](fc17-m01-skills.md)

← [Framework de decisão - vira ou não skill](../m01-skills/fc17-m01-a07-framework-de-decisao-vira-ou-nao-skill.md) · [Skill N3](../m01-skills/fc17-m01-a09-skill-n3.md) →

## Material complementar

### Material complementar


### Engenharia de `description` de Skills

#### 1. A ideia central

A `description` de uma skill **não é documentação**. É um **classificador**: o único texto que a LLM lê para decidir se a skill dispara ou não naquele pedido do usuário.

Como qualquer classificador, ela pode ser **construída** com um processo repetível e **avaliada** com números — em vez de ser escrita "no feeling" e ajustada por opinião.

Este material apresenta dois prompts auxiliares que automatizam esse ciclo:

| Prompt | Função |
|---|---|
| **Gerador de description** | Transforma "o que a skill faz / produz" em uma description no formato de 4 partes |
| **Otimizador de description** | Mede a description atual, reestrutura mirando os erros e devolve a vencedora |

> **Importante:** esses prompts são *ferramentas de apoio*, não obrigatórios. Você pode pedir diretamente à LLM que leia a skill e gere a descrição. O valor do prompt está em **padronizar a triagem mental** — garantir que a decisão siga sempre o mesmo critério, e não o humor do dia.

---

#### 2. Prompt 1 — Gerador de description

##### 2.1 O prompt

```markdown
Você escreve a `description` de uma skill — é um CLASSIFICADOR que decide se a
skill dispara, não documentação.

Entrada:
- O que a skill faz:
  <preencher>
- O que ela produz:
  <preencher>

Gere a description na fórmula de 4 partes, em frase corrida (folded scalar),
≤ 1536 caracteres:
1. Quando usar
2. Gatilhos concretos entre aspas — 4 a 6 frases que um usuário REALMENTE
   digitaria
3. Quando NÃO usar → cite a skill vizinha pelo nome
4. O que produz

Regras: verbos de ação; nada de "helps with"/marketing; não repita o nome da
skill; gatilhos realistas. Devolva só o bloco YAML da description.
```

##### 2.2 A fórmula de 4 partes

| Parte | Papel no classificador |
|---|---|
| **1. Quando usar** | Define a região positiva do espaço de decisão |
| **2. Gatilhos concretos** | Ancoram o classificador na linguagem real do usuário, não na linguagem do autor da skill |
| **3. Quando NÃO usar** | Desenha a **fronteira** — é o que evita colisão com skills vizinhas |
| **4. O que produz** | Confirma a decisão pelo *output esperado*, não só pelo tema |

A parte 3 é a mais negligenciada e a que mais elimina falso-positivo. Citar a skill vizinha **pelo nome** é o que dá à LLM um lugar concreto para redirecionar.

##### 2.3 Regras de escrita

- **Verbos de ação** — "gera", "analisa", "converte". Não "auxilia com", "ajuda a".
- **Zero marketing** — "poderosa", "completa", "inteligente" não carregam sinal de classificação.
- **Não repetir o nome da skill** — ele já está no campo `name`; repetir gasta caracteres sem ganho.
- **Gatilhos realistas** — frases que alguém digitaria de fato, incluindo variações informais.
- **Folded scalar, ≤ 1536 caracteres** — frase corrida, sem listas dentro do YAML.

##### 2.4 Fluxo prático (o do vídeo)

```
1. Peça à LLM:  "Leia a skill <nome> e me responda o que ela FAZ e o que PRODUZ"
2. Copie as duas respostas para dentro do prompt gerador
3. Rode o prompt  →  recebe a description em formato de 4 partes
4. Peça:  "Aplique essa description na skill <nome>, traduzindo para inglês"
```

O passo 4 é o padrão **pensar em PT-BR, entregar em EN**: você raciocina no idioma em que é mais preciso, e a skill fica no idioma em que é consumida. A tradução é o último passo, nunca o primeiro.

##### 2.5 Exemplo preenchido — skill `message-commit`

**Entrada:**

> **O que faz:** gera uma mensagem de commit descritiva analisando o `git diff`. Acionada quando o usuário pede ajuda para escrever mensagens de commit, revisar mensagens de commit ou revisar mudanças no stage.
>
> **O que produz:** mensagem no formato Conventional Commits — `tipo(escopo): descrição`.
>
> | Entrada informal | Saída |
> |---|---|
> | Added user authentication with JWT tokens | `feat(auth): add JWT token-based user authentication` |
> | Fixed bug in payment processing | `fix(payment): resolve bug in payment processing` |
> | Updated README with installation instructions | `docs(readme): update installation instructions in README` |

---

#### 3. Prompt 2 — Otimizador de description

##### 3.1 O prompt

```markdown
Objetivo: melhorar uma description MEDINDO, não opinando.

PASSO 1 — Conjunto de teste (monte uma vez):
- 8 pedidos que DEVEM disparar (positivos, fraseados de formas variadas)
- 8 que NÃO devem: 4 da skill vizinha, 2 "quase-mas-não", 2 triviais
Separe 60% para treino e 40% para teste (held-out).

PASSO 2 — Pontue a description ATUAL no conjunto de TREINO:
para cada pedido, decida SÓ pela description se a skill dispararia (SIM/NÃO).
Compare com o gabarito. Liste os ERROS: falso-positivo (disparou e não devia)
e falso-negativo (não disparou e devia).

PASSO 3 — Reestruture mirando os erros:
- falso-negativo → adicione gatilho / clareza no "quando usar"
- falso-positivo → aperte a fronteira / reforce o "NÃO use"
Mude só o necessário.

PASSO 4 — Repontue a nova versão nos MESMOS itens de treino.
Subiu → adota. Não subiu → descarta e tenta outro ajuste.
Repita até 3 iterações sem ganho, ou acerto total.

PASSO 5 — Só no fim, pontue a melhor versão no conjunto de TESTE (held-out).
Esse é o número honesto — evita "decorar" os 16 do treino.

Devolva: tabela iteração × score, a melhor description, e os casos ainda
errados no teste.
```

##### 3.2 Por que a composição do dataset é assim

O conjunto de 16 itens não é arbitrário — cada bloco testa uma falha diferente:

| Bloco | Qtd | O que expõe |
|---|---|---|
| **Positivos variados** | 8 | Falso-negativo por vocabulário: a description só reconhece a frase "canônica" |
| **Da skill vizinha** | 4 | Colisão de fronteira — o erro mais comum e mais caro |
| **"Quase-mas-não"** | 2 | Casos-limite: mesmo domínio, intenção diferente |
| **Triviais** | 2 | Disparo indevido em pedidos genéricos ("oi", "me ajuda") |

Sem os 8 negativos, uma description do tipo "use sempre que envolver git" tira nota máxima — e na prática atropela todas as skills vizinhas.

##### 3.3 Por que separar treino e teste

Ao iterar sobre os mesmos itens, você acaba ajustando a description **àqueles 16 casos específicos** em vez de ao problema real — o equivalente a decorar o gabarito. O conjunto held-out (40%) nunca é usado durante a otimização; ele só aparece no Passo 5.

**O número que vale é o do teste.** O do treino é otimista por construção.

##### 3.4 A regra de ouro do Passo 3

> **Mude só o necessário.**

Cada erro tem um remédio específico, e um só:

| Erro | Diagnóstico | Correção |
|---|---|---|
| **Falso-negativo** | A description não cobre uma forma de pedir | Adicionar gatilho ou clarear o "quando usar" |
| **Falso-positivo** | A fronteira está frouxa | Apertar o "NÃO use" / nomear a skill vizinha |

Reescrever a description inteira a cada rodada destrói a medição: você não sabe mais **qual** mudança causou o ganho ou a perda.

##### 3.5 Critério de parada

- **3 iterações sem ganho** → o teto daquela abordagem foi atingido; o problema provavelmente é de *escopo da skill*, não de redação.
- **Acerto total no treino** → pare e vá para o held-out.

##### 3.6 O que a saída revela

No exemplo da aula, o otimizador **removeu um trecho** e **acrescentou outro** — não reescreveu tudo. Esse é o comportamento correto:

> "Tem coisas boas, mas podemos melhorar retirando este pedaço e adicionando este."

Comparar o estado inicial com o final (via `git diff`) torna visível exatamente qual fronteira estava frouxa. Se ainda não há commits, compare manualmente com a versão anterior — o objetivo é ver **o delta**, não só o resultado.

---

#### 4. Ciclo completo

```
[Skill existente]
        │
        ▼
"O que FAZ / O que PRODUZ"  ──►  PROMPT GERADOR  ──►  description v1 (4 partes)
                                                              │
                                                              ▼
                                                      Aplicar na skill (EN)
                                                              │
                                                              ▼
                                                     PROMPT OTIMIZADOR
                                                              │
                                        ┌─────────────────────┴──────────────┐
                                        ▼                                    ▼
                              dataset 16 itens                    scoring / reestrutura
                              (60% treino / 40% teste)                       │
                                                                             ▼
                                                              score held-out + vencedora
                                                                             │
                                                                             ▼
                                                                   git diff → revisão
```

---

#### 5. Pontos de atenção

1. **Estes prompts são andaimes, não muletas.** A LLM pode gerar os próprios prompts. O que ela não gera por você é a **triagem mental** — a decisão sobre qual skill deve existir, onde ficam as fronteiras e o que é escopo demais.

2. **Você não é obrigado a usar os prompts.** Pedir direto ("leia a skill e melhore a description") funciona. O prompt estruturado só garante consistência entre skills e entre sessões.

3. **PT-BR para raciocinar, EN para entregar.** Aplique a tradução no fim, quando o conteúdo já está resolvido.

4. **Score de treino não é resultado.** Só o held-out conta.

5. **Description de 4 partes não é burocracia.** Cada parte corresponde a um tipo de erro de classificação que ela previne.

---

#### 6. Checklist rápido

- [ ] Description tem as 4 partes (quando usar / gatilhos / quando NÃO usar / o que produz)
- [ ] 4 a 6 gatilhos entre aspas, com fraseados realistas e variados
- [ ] Skill vizinha citada **pelo nome** na parte "NÃO use"
- [ ] Verbos de ação; sem "helps with" e sem marketing
- [ ] Nome da skill não repetido no texto
- [ ] Folded scalar, ≤ 1536 caracteres
- [ ] Dataset de 16 itens montado (8 positivos / 4 vizinha / 2 quase / 2 triviais)
- [ ] Split 60/40 feito **antes** de qualquer iteração
- [ ] Score final medido no held-out, não no treino
- [ ] `git diff` revisado para ver exatamente o que mudou

## Transcrição

**[00:00]** Bom, pessoal, uma outra ferramenta que é muito interessante da gente trabalhar é a utilização de prompts, né? E como eu mostrei em uma das aulas, a gente tem ali o nosso prompt, por exemplo, de triagem de skills. Mas a gente não consegue, não existe só ele, na verdade. A gente pode construir vários outros prompts que vão nos ajudar a trabalhar com a criação das nossas skills. Isso de forma bem isolada, né? do uso do Cloud de fato. E para demonstrar isso para vocês, o que eu preparei? Preparei mais dois prompts, no qual vai nos ajudar a trabalhar ali com a parte de descrição. Então, a primeira peça aqui que nós temos é o nosso prompt para gerar uma descrição.

**[00:51]** Description, gerador de description. Já tenho esse carinha aqui. Basicamente, a ideia é que eu falo que ele é um cara responsável por escrever a descrição de uma skill, digo que é um classificador, e aqui tenho as minhas entradas. Gero a minha description utilizando a fórmula das quatro partes que eu já havia citado para vocês. Beleza? Essa seria a nossa primeira forma de se trabalhar. Vamos pegar aqui um exemplo das skills que nós temos, tá?

**[01:37]** E vamos aplicar esse mesmo prompt dentro das nossas skills aqui, tá? Lembrando que isso aqui basicamente é só para nos auxiliar, tá, pessoal? Você pode vir aqui na própria AI e pedir para que ele gere a sua skill, pedir para que ele gere a sua descrição. E assim por diante. Logo, inclusive, a gente já chega nesta etapa. Então, para nos auxiliar aqui, vamos fazer o seguinte. Vamos pegar aqui a nossa skill de message commit. E eu vou fazer o seguinte. Leia a skill message commit e me responda o que a skill faz e o que a skill produz.

**[02:29]** Esse cara aqui não precisa neste primeiro momento. Vamos aguardar aqui. O resultado. E entender. O que vai ser apresentado para nós. Prontinho. Temos aqui o resultado. Show. Então o que a skill faz. E o que ela produz. Eu já tenho aqui. Vou basicamente copiar e colar. Esse aqui. Vou retirar por enquanto. Vou pegar isso aqui.

**[03:18]** E vamos ver. qual que vai ser o resultado. E aí, olha só que legal, ele já me traz novamente uma skill aqui, na verdade uma descrição, né? Já muito mais evoluída, vamos dizer assim. E aí, o que eu posso fazer? Aplique essa descrição na skill message commits, porém, traduza para inglês. Que é aquilo que eu havia conversado com vocês. A gente trabalha em português. Onde a gente se sente mais confortável. E pede para aplicar. Em inglês. E aqui.

**[04:13]** Prontinho. Já temos. O nosso. Description. Aplicado. Agora imagina o seguinte. Imagina que eu quero. Realizar. Uma. Batalha. Para entender. Como que eu posso melhorar ainda mais. essa minha descrição, tá? Pra isso, eu tenho um outro prompt, ok? Que é este carinha aqui, que vocês também podem utilizar. E aí, ele tem como principal objetivo o quê? Melhorar a nossa description. E aí, através disso, ele vai fazer três passos essenciais, tá? E no final, mais dois apenas pra pontuar. Então, o primeiro passo vai montar um conjunto de teste, depois ele vai pontuar as restrições atuais, depois ele vai reestruturar mirando nos erros baseados na pontuação feita acima.

**[05:16]** E no passo 4 e 5, basicamente, vai pontuar de acordo com as novas versões e me dar a vencedora. Então, eu posso pegar esse cara aqui, voltar aqui e agora... que eu estou naquele contexto ainda de mudança da minha description, eu posso vir aqui e pedir para que ele faça esse processo de pontuação. Olha só que legal. Temos aqui já o resultado. Vamos ver qual foi o resultado. Então, passo 1, criei aqui meu dataset. Dá uma olhada aqui. Criei as minhas negativas. Passo 2, fiz o processo de scoring.

**[06:07]** Passo 3, reestruturei, baseado no meu scoring. E passo 5, tenho aqui as minhas versões. Neste caso, olha só o que aconteceu. Ele foi já lá no meu arquivo e já fez o meu update. E repare o seguinte, que ele só tirou um pedaço. Então, através desse prompt, eu consegui reclassificar isso, de tal forma que... A RLM analisou e falou, opa, tem coisas boas, mas podemos melhorar dessa forma aqui, retirando esse pedaço e adicionando isso aqui. Se a gente for na GIF, vamos dar uma olhada aqui na nossa GIF, na verdade não vai ter a GIF em si, pelo fato de que a gente ainda não tem nenhum comentário, né?

**[07:01]** Mas se a gente comparar com o nosso estado inicial, a gente percebe que já temos aqui uma descrição muito... mais assertiva, seguindo aquele formato mental que nós havíamos passado. Então, apenas aí uma forma também de vocês aprimorarem a descrição de vocês de uma forma um pouco mais automatizada. Lembrando que tudo que eu estou passando aqui nessas questões de prompt e tudo mais, a gente consegue fazer em conjunto com a LLM também. Inclusive pedir para que a LLM gere esses prompts para a gente. Mas é ideal que a gente crie essas triagens dentro da nossa cabeça, para a gente tomar decisão correta e pedir para que as skills, a forma de criação seja feita da melhor maneira possível. Beleza?

---

← [Framework de decisão - vira ou não skill](../m01-skills/fc17-m01-a07-framework-de-decisao-vira-ou-nao-skill.md) · [Skill N3](../m01-skills/fc17-m01-a09-skill-n3.md) →
