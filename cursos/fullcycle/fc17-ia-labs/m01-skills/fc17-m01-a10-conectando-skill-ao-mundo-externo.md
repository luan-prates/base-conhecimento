---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "IA Labs"
modulo: "Skills"
aula: 10
titulo: "Conectando skill ao mundo externo"
duracao: "12:57"
status: transcrita
conteudo_id: 18275
video_id: "b2ea1a20-e3a2-43e7-90d8-7a8ae7fbf415"
temas: []
---

# Conectando skill ao mundo externo

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [IA Labs](../fc17-ia-labs.md) › [Skills](fc17-m01-skills.md)

← [Skill N3](../m01-skills/fc17-m01-a09-skill-n3.md) · [Best practice - skills](../m01-skills/fc17-m01-a11-best-practice-skills.md) →

## Material complementar

### Material complementar


### Evoluindo uma Skill: Referências, Progressive Disclosure e Integração Externa

#### Guia rápido — instalando e configurando o `gh`

**Instalação**

| Sistema | Comando |
|---|---|
| macOS | `brew install gh` |
| Windows | `winget install --id GitHub.cli` (ou `choco install gh` / `scoop install gh`) |
| Debian / Ubuntu | `sudo apt update && sudo apt install gh` |
| Fedora / RHEL | `sudo dnf install gh` |
| Arch | `sudo pacman -S github-cli` |
| Qualquer Linux | Baixe o binário em `github.com/cli/cli/releases` |

> Em Debian/Ubuntu antigos o `gh` pode não estar nos repositórios padrão — nesse caso use o repositório oficial do GitHub CLI ou o binário direto.

**Verificar**

```bash
gh --version
```

**Autenticar**

```bash
gh auth login
```

O fluxo interativo pergunta:

1. `GitHub.com` ou `GitHub Enterprise Server`
2. Protocolo preferido: **HTTPS** (recomendado) ou SSH
3. Autenticar o Git com as credenciais do `gh`? → **Yes**
4. Método: **Login with a web browser** (mais simples) ou **Paste an authentication token**

Para ambientes sem browser (CI, servidor, container):

```bash
echo "$GITHUB_TOKEN" | gh auth login --with-token
```

**Conferir o estado da autenticação**

```bash
gh auth status
```

Deve retornar algo como: logado em `github.com` como `seu-usuario`, com os escopos ativos.

**Escopos necessários para o caso da aula**

Para criar e editar issues, o token precisa de `repo`. Se faltar, ajuste:

```bash
gh auth refresh -s repo
```

**Comandos usados na skill**

```bash
gh issue list --search "in:title [TRIAGE] Pendency #123" --state all --json number,title
gh issue create --title "..." --body-file corpo.md --label triage
gh issue comment 42 --body-file atualizacao.md
gh issue edit 42 --body-file corpo.md
```

**Erros comuns**

| Sintoma | Causa provável | Correção |
|---|---|---|
| `gh: command not found` | Não instalado / fora do `PATH` | Reinstale ou ajuste o `PATH` |
| `You are not logged into any GitHub hosts` | Sem auth | `gh auth login` |
| `no git remote found` | Repositório local sem `origin` | `git remote add origin <URL>` |
| `HTTP 403` ao criar issue | Escopo insuficiente ou issues desabilitadas | `gh auth refresh -s repo` / habilitar issues no repo |
| Comandos rodam no repo errado | `gh` infere pelo diretório atual | Use `--repo owner/nome` explicitamente |

---

## Transcrição

**[00:00]** Bom, pessoal. Então, dando continuidade aqui, vamos imaginar o seguinte. Agora que a gente tem nosso Pendency Create aqui com um script, vamos imaginar que eu quero agora adicionar a minha questão de referências, tá? E fazer com que eu extraia aquela política e faça com que aquela política seja jogada em uma referência. O que eu tenho que fazer? Eu vou pedir, então, para alterar a minha esquina. Na prática, Vai ser dessa forma. Analise passo a passo a skill existente chamada Tenancy Page. Atualmente a política, vou dar uma olhada aqui, como está sendo o nome de classificação. Está dentro do skill .md.

**[00:59]** Seguindo as práticas, faça referência, crie diretório. reference que gere um arquivo específico de referência. Após isso, atualize skill .md contendo essa referência e vamos ver o que vai acontecer. Então, a partir de agora, o que nós estamos fazendo aqui? Nós estamos usando e abusando o lado progressive disclosure. Então, vamos ver o que vai ser aqui. O resultado.

**[01:46]** Vou mover as minhas classificações lá para dentro de reference. Aparentemente, vai dar certinho. Já está criando aqui. Perfeito. Vamos só verificar se ele vai fazer a referência dentro do nosso skill. Porque, afinal de contas, se eu tiro daqui, eu tenho que fazer o update do meu skill .md linkando com a minha referência. Vamos dar uma olhada aqui. Show de bola. E vamos ver. Qual foi o resultado? Temos aqui. Reference. Perfeito. E aqui. Deixa eu ver. Se a gente tem. O nosso link. E temos sim. Está aqui. Reference. Classification. Policy. Perfeito.

**[02:35]** O que a gente vai fazer? Vamos rodar. E ver. A nossa skill rodando. Para a gente ver. Qual vai ser. O resultado atual. Está aí. Nosso resultado. E conforme a gente pode perceber, Está bem coerente com aquilo que já havíamos visto, né? Vamos só ver o que vai ter aqui de baixo e também das nossas recomendações. Tô de bola. Perfeito, pessoal. Então, até aqui, tudo certo. O que a gente vai fazer a partir de agora? Agora que nós temos aqui uma skill N3 com referência, script e o nosso skill .md, nós vamos adicionar algo um pouco a mais, tá? Bom, como agora... Eu já tenho o processo de classificação acontecendo.

**[03:23]** Eu tenho que jogar isso aqui para algum lugar. Afinal de contas, só classificar não faz muito sentido. Preciso ter, de fato, uma ação para isso depois ser ajustado e tudo mais. Então, o que a gente vai fazer? Eu vou vir aqui no Git. Gerei este repositório. Para esta demo, vou utilizar o GitHub CLI. Podemos utilizar GitHub CLI, podemos utilizar API do GitHub via Personal Token, ou se você preferir também, podemos utilizar o próprio MCP do GitHub, que através de Docker ou da própria instalação a gente consegue fazer o uso. No meu caso, vou utilizar o CLI, que acaba sendo algo que todo mundo já tem na sua máquina e acaba sendo mais fácil de demonstrar para vocês.

**[04:17]** Mas fiquem à vontade para escolher aquilo que... melhor, com vocês. Então, o que eu vou fazer? Como eu disse, criei um repositório, vou agora botar essas informações dentro do meu repositório, aquele projetinho e tudo mais, junto, inclusive, com o Cloud Skills, e vamos rodar. Após isso, pego o relatório, abro uma nova issue. E, obviamente, quem vai fazer tudo isso vai ser a nossa skill. Beleza? Então, Vamos lá. Voltando aqui para o nosso VS Code, a gente vai fazer o seguinte. Agora, faça a seguinte alteração na skill.

**[05:06]** Após o processo de classificação e recomendação, utilize a ferramenta GH GitHub CLI para... Criar uma nova ficha contendo todas as informações e recomendações. O ponto importante aqui é que eu já estou logado no meu GitHub. Então, a única coisa que eu preciso fazer aqui é, primeiro, garantir que eu esteja logado, já com tudo certinho, e depois, obviamente, jogar o meu projeto para o meu repositório remoto.

**[05:57]** Que ainda não aconteceu. E a gente vai fazer isso logo mais. Então dando continuidade aqui. Pontos de atenção. Relacionado a. Idpotência. Ou dedup. Se a issue. Já existir. Apenas atualize -a. E se não existir. Será necessário. A criação. Adicione isso como. um novo passo da nossa skill. Vamos ver o que vai acontecer.

**[06:46]** Retornando aqui, pessoal, vamos dar uma olhada no que aconteceu. Como vocês podem perceber, novamente, foi gerado aqui o nosso skills.md, na verdade, atualizado. E a gente pode ver que foi surgido mais um passo, que é o passo 4. E aí o que acontece? Primeiro ele faz aqui o processo de pré-checagem, depois verifica se existe a issue, monta o corpo, cria ou atualiza e confirma no chat. Note que como eu não pedi nada referente à criação de scripts e tudo mais, o que aconteceu? Ele veio para dentro da skill.

**[07:32]** E aqui a gente já começa a falar um pouco de boas práticas, né? E uma dessas boas práticas é tentar manter... no skill .md o mais clean possível, o mais linear possível. Quando eu digo linear, estou me referindo a, por exemplo, aqui já tem a presença de bash, de gh -cli, enfim, tem bastante coisa. Tinha a parte de classificação, que agora a gente removeu, jogou para as nossas referências. Então, com o tempo, a gente vai vendo a necessidade também de refatorar as nossas skills mediante o projeto que está evoluindo a todo momento, beleza? Então, vamos lá. Primeira coisa, vamos dar um reload na skill aqui bem rapidamente e vamos fazer um dependence create, tá? Em contrapartida, no momento em que ele estava rodando aqui, eu vou mostrar para vocês o meu browser, que eu já fiz o meu commit lá para dentro do repositório, tá?

**[08:38]** Retornando aqui no VS Code, vamos dar uma olhada de como que está indo. Bom, temos aqui o resultado, tá? E aí tivemos de novo o mesmo resultado, porém no momento da issue falou que não foi publicado. Isso porque, olha só, temos aqui um programinha com o GitHub. E o que eu vou fazer? Peguei lá a minha URL e já coloquei aqui para que a gente consiga passar a nossa origem remota. E aí, olha só, Já entramos, inclusive, na parte ali do dia a dia, do processo de debugging, né? Então, vimos que a skill foi feita, foi elaborada, porém, caímos num pequeno erro. Temos que corrigir e aí a gente vai utilizando os nossos artifícios, tá? Nesse caso, apenas de demo, vou passar o meu URL, beleza?

**[09:31]** Criei o repositório, já coloquei as informações lá e agora ele automaticamente... Vai fazer a criação da minha issue. Vamos lá. Aguardando. Bom, retornando aqui. E agora a issue foi criada com sucesso. Só que se vocês repararem. Logo aqui em cima. Vamos ver onde que está. Olha só. Ela foi criada via std. Não foi via skills. Mas apenas a cargo de demonstração. Se a gente vir aqui na issue. A gente tem aqui a nossa triagem de acordo com aquilo que a gente viu ali no chat. Para ser resolvido isso de uma vez por todas, o que a gente tem que fazer? A gente tem que adicionar o seguinte.

**[10:24]** Adicione na skill uma verificação. Deixa eu colocar qual o nome da skill. Se não existir a origem remota, qual é a URL do GitHub? Pergunte ao usuário. Utilize. Ask tool. Antes de. Realizar. O processo. De criação. Da issue. Garantindo sempre. Que. O repositório remoto. Exista.

**[11:13]** Vamos ver. Qual que vai ser o resultado. Show de bola. Aparentemente. Tudo certo. Para a gente fazer. O teste. Vamos fazer o seguinte. Pessoal. Vou voltar aqui no meu browser. Vou. Fechar. Esse carinha aqui. E após isso, a gente vai voltar no VS Code e vamos rodar novamente. Só que, para rodar novamente, eu vou aqui no outro Cloud meu, no qual eu fiz o seguinte. Eu peguei somente a minha skill, juntamente com o projeto, e separei em um novo diretório, naveguei até ele e agora abri a minha sessão de Cloud. Com isso feito, vou gerar novamente.

**[12:02]** E aí, como vocês podem perceber agora, ele já me deu o resultado e já está publicando lá no GitHub. Então, ele verificou, fez aquela verificação que a gente pediu, viu que realmente existe, viu que não tem nenhuma I.S., porque a gente deletou e agora vai publicar. Dessa forma, o que a gente fez? A gente conseguiu incluir mais uma questão dentro daquela própria skill que nós começamos. Inicialmente, fazia muita coisa, depois... Passamos a fazer o script, agora temos a referência e agora a gente tem o nosso contato aí com o mundo externo, né? Para mostrar para vocês que também a gente consegue fazer desta forma, tá? Então, voltando aqui, só para vocês darem uma olhada, temos aqui novamente a nossa publicação, beleza?

**[12:54]** Show de bola então, pessoal!

---

← [Skill N3](../m01-skills/fc17-m01-a09-skill-n3.md) · [Best practice - skills](../m01-skills/fc17-m01-a11-best-practice-skills.md) →
