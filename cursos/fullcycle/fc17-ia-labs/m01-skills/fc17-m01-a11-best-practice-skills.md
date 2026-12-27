---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "IA Labs"
modulo: "Skills"
aula: 11
titulo: "Best practice - skills"
duracao: "16:46"
status: transcrita
conteudo_id: 18276
video_id: "6d94593c-9236-4e4e-abd3-7cd878c5248f"
temas: []
---

# Best practice - skills

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [IA Labs](../fc17-ia-labs.md) › [Skills](fc17-m01-skills.md)

← [Conectando skill ao mundo externo](../m01-skills/fc17-m01-a10-conectando-skill-ao-mundo-externo.md) · [Orquestração de Skills e subskills](../m01-skills/fc17-m01-a12-orquestracao-de-skills-e-subskills.md) →

## Material complementar

### Material complementar


### Boas Práticas na Criação de Skills

#### Os 6 princípios

| # | Princípio | Resumo |
|---|-----------|--------|
| 1 | **Description é tudo** | Específica, com gatilhos concretos e "Do NOT use". Vaga = não dispara ou dispara demais. |
| 2 | **Uma responsabilidade por skill** | Review, test-gen e scaffold são três skills, não uma. |
| 3 | **Empurre peso para o nível 3** | Corpo curto e imperativo; checklist e spec longa vão para `references/`. |
| 4 | **Script > prosa para o determinístico** | Pipeline sempre igual vira script bundleado — resultado consistente. |
| 5 | **Segurança: você roda código alheio** | Inspecione antes de instalar; restrinja com `allowed-tools`. |
| 6 | **Enxuto e versionado** | Skills de projeto no git, revisadas em PR. Não acumule. |

---

#### 1. Description é tudo

A `description` é o único ponto de contato entre o pedido do usuário e a decisão de carregar (ou não) a skill. Ela precisa de:

- **Gatilhos concretos** — os termos, extensões e verbos que realmente aparecem nos pedidos.
- **Cláusulas de exclusão** (`Do NOT use for...`) — tão importantes quanto os gatilhos positivos.

Uma description vaga tem dois destinos: **não dispara** quando deveria, ou **dispara demais** e atropela skills mais especializadas.

#### 2. Uma responsabilidade por skill

Skill = habilidade. Mas cuidado com a armadilha do granular: **o que é "uma responsabilidade" varia por projeto**. O seu granular não é o granular do colega ao lado, nem o do projeto vizinho.

Por isso, antes de escrever qualquer coisa, faça a **triagem mental**: o que de fato é uma responsabilidade aqui? Às vezes uma responsabilidade legítima envolve duas habilidades — e tudo bem. O que não pode é o balaio de gatos.

E quando a responsabilidade cresce, a saída não é inchar a skill: é usar **sub-skills**. Uma skill de revisão de código pode chamar sub-skills com as convenções específicas de cada camada. Geração de teste pode se dividir em unit / integration / e2e. Scaffold pode se dividir por artefato (repository, service, controller, adapter), cada um com suas convenções — e ainda com as convenções do framework acima das suas.

#### 3. Empurre peso para o nível 3

O corpo da skill (nível 2) deve ficar **curto e imperativo**: passo a passo, checklist, critérios de aceite. Todo o resto — convenções longas, specs, tabelas de referência — vai para o **nível 3**: `references/` e `scripts/`.

Fluxo prático:

1. Escreva a skill do jeito que você acha que ela deve ser.
2. Teste.
3. Empurre para o nível 3: o que vira referência, vira referência.
4. Verifique se algo pede script local; se sim, aparte.
5. Repita, sempre mirando o menor corpo possível.

> Regra de bolso: enquanto a convenção é pequena, ela pode viver no corpo. Assim que começa a crescer e gerar novos itens a cada iteração, é hora de mover para uma referência e linkar.

#### 4. Script > prosa para o determinístico

A pergunta é uma só: **isso precisa ser determinístico?**

Se sim, vira script no bundle. Script garante resultado consistente; prosa em markdown é interpretação. Um pipeline que roda sempre igual não deveria depender de o modelo reinterpretar a instrução a cada execução.

#### 5. Segurança: você roda código alheio

Vale tanto para skills que você baixa da internet quanto para scripts de terceiros que você embute na sua própria skill.

- **Inspecione antes de instalar.** Sempre.
- **Restrinja com `allowed-tools`.** Mesmo que exista algo malicioso, a lista de ferramentas permitidas é uma camada extra: só aquilo passa.

#### 6. Enxuto e versionado

**Trate suas skills como código.** Skill de projeto vive no git. Mudança entra via PR, revisada como qualquer outro código. Mesma disciplina, mesma consistência. E não acumule skill morta.

---

#### Estudo de caso: `dev-helper` (o que NÃO fazer)

Uma skill com a descrição *"ajuda com código, ajuda com revisão, testes e outras coisas do dia a dia"*.

**Problemas:**

- **Descrição abrangente demais** — qualquer pedido de revisar, implementar ou testar dispara.
- **Item coringa** — "outras coisas do dia a dia de dev" é um convite ao falso positivo.
- **Múltiplas responsabilidades** — revisa código, gera teste e gera scaffolding, tudo num lugar só.
- **Sem `Do NOT use`** — nada delimita a fronteira com skills mais especializadas.
- **Faz um monte de coisa e não faz nenhuma muito bem.**

**Teste que você pode rodar agora:** peça ao próprio Claude para auditar sua skill.

> *Vá dentro da skill `dev-helper`. Verifique em quais pedidos do dia a dia essa skill dispararia indevidamente. Me fale o motivo. E ao final exiba uma tabela.*

No exemplo da aula, de 12 pedidos analisados, apenas 2 eram de fato do escopo da skill. Debugar erro, refatorar função, escrever mensagem de commit — todos dariam falso positivo. **Use a ferramenta a seu favor no processo de criação.**

#### Estudo de caso: `test-generation` (o que fazer)

A mesma ideia, bem estruturada:

- **Descrição desenvolvida**, com gatilhos claros.
- **`allowed-tools` declarado** no front matter.
- **Passo a passo imperativo** no corpo.
- **Script determinístico** para a parte que precisa ser sempre igual.

**Os 3 passos:**

1. **Encontrar o que está sem teste** — script bash faz a busca determinística por `.test` / `.spec`.
2. **Aplicar a convenção do time** — ainda pequena, então vive no corpo. Quando crescer, vira referência linkada.
3. **Gerar o código** — com base no que foi encontrado + convenções.

**Resultado na prática:** testes gerados para `totalCarrinho` (carrinho vazio, itens nulos, soma de preço, soma de quantidades) e `aplicarCupom` (sem alteração, percentual, 100%). Nos casos com banco de dados, mock aplicado automaticamente — buscar, salvar, erro e render. Tudo seguindo **exatamente** a convenção definida na skill.

---

#### O contraste

| `dev-helper` | `test-generation` |
|---|---|
| Descrição vaga, item coringa | Descrição específica com gatilhos |
| Três responsabilidades misturadas | Uma responsabilidade |
| Tudo no corpo | Script para o determinístico |
| Sem `allowed-tools` | `allowed-tools` restrito |
| Falsos positivos constantes | Dispara quando deve |
| Resultado imprevisível | Resultado alinhado à expectativa |

Parece simplista à primeira vista. Mas seguir esse passo a passo mental traz, com o tempo, uma facilidade enorme de criação e de exploração das ideias que podem virar skills.

## Transcrição

**[00:00]** Bom pessoal, então vamos dar continuidade aqui e dessa vez a gente vai falar um pouco sobre boas práticas quando nós estamos trabalhando aí na criação das nossas skills, tá? Até então a gente falou um pouco sobre boas práticas, porém foi bem específico ali em algumas partes do Front Matter, tá? E nessa aula eu queria focar exatamente a nível da skill de forma geral, porque também existem alguns pontos que a gente precisa ter atenção no momento que a gente vai trabalhar neste processo de criação. Então, vamos nessa. Primeira coisa que é importante a gente entender é que existem aqui seis itens. Inclusive, já criei aqui um novo arquivo. Vou abrir ali na preview para ficar mais fácil a gente conversar sobre cada item desse. Alguns vão acabar sendo repetitivos. Por quê?

**[00:47]** Porque a gente já começou a falar sobre isso, mas é válido para a gente revisar e dar mais ênfase. Então, a primeira coisa é em relação à nossa description. que tem a necessidade de ser específica e ter os nossos gatilhos concretos, como, por exemplo, o do not use e também o must use e coisas relacionadas. E, obviamente, se algo for vago, ele vai ou não disparar ou disparar demais sem a necessidade. A partir disso, nós temos o ponto 2, que é uma skill é igual a uma responsabilidade. E aqui é um ponto que eu gostaria de tocar. E entrar um pouco mais dentro disso aqui, porque essa questão pode causar algumas dúvidas. Aqui nós estamos falando de responsabilidade.

**[01:34]** Existem projetos que uma responsabilidade pode ser mais de uma habilidade. E por que eu estou falando isso? Porque skills é habilidade. Então, muitas vezes nós pensamos que eu tenho que tratar isso aqui de forma muito granular. E aí, a gente tem que ter esse discernimento que, às vezes, o meu granular é diferente em um projeto que é diferente do outro projeto, ou que é diferente da granularidade lá do seu amiguinho, do seu companheiro de trabalho. Então, como é algo muito particular essa questão de granularidade, a gente deve primeiro fazer a nossa triagem mental.

**[02:21]** E entender o que de fato é uma responsabilidade. Mesmo que envolva duas habilidades. Porque a partir disso a gente consegue trabalhar com skills, sub -skills e coisas nesse sentido. Inclusive é algo que a gente vai falar daqui a pouco sobre isso. Item 3. De boas práticas. A gente precisa já tentar ao máximo que nós conseguirmos empurrar o peso de toda a nossa skill. para dentro dos itens de nível 3, que seria a parte de referências e scripts. Ou seja, com isso a gente garante que o nosso corpo da skill fique curto, fique imperativo, tenha um checklist ali, critérios de aceite, né? E caso a gente tenha algum tipo de convenção, spec, coisas nesse sentido, a gente vai...

**[03:17]** acabar colocando dentro dos itens de nível 3, como referência, scripts e coisas nesse sentido. O item 4 aqui é muito importante também, que é acerca de quando priorizar o uso de scripts e prosa, que é basicamente a nossa instrução markdown. E a análise que a gente deve tomar é o seguinte, se por acaso eu tenho algo que precisa ser determinístico, é muito provável que ele vai virar um script dentro daquele bundle que nós estamos criando. Por quê? Porque isso garante um resultado consistente. Então, toda vez que a gente for criar uma skill, ponto importante são esses dois itens. Primeiro, eu faço a minha skill da forma que eu acho que ela deve ser. testo ela, mas depois eu já vou tentando jogá -la para o nível 3, separando ali as minhas referências, aquilo que pode virar referência, vou verificando se existe a necessidade da inclusão de scripts internados locais, se sim, já aparto também e tento sempre visar o meu corpo o menor possível, tá?

**[04:26]** Finalizando, nós temos os itens de segurança, ou seja, se você estiver executando ou utilizando qualquer tipo de skill, Alheia, isso serve tanto para skills que você baixa e acha na internet, como também scripts de terceiro que você vai utilizar dentro da sua skill. É muito importante que a gente inspecione antes de trabalhar a instalação ou qualquer coisa nesse sentido. E, óbvio, em questões de segurança, a gente tenta sempre trabalhar com allowed tools, porque dessa forma, mesmo que existam determinados scripts que sejam maliciosos, a gente consegue, através do allowed tool, Dizer somente aquelas ferramentas estarão permitidas nessa skill. Logo, é uma camada a mais de segurança. Para finalizar, a parte de versionamento dentro do nosso projeto.

**[05:17]** Por padrão, assim como o nosso código, a gente tende a versionar a nossa skill via Git. E toda vez que existe uma mudança, o que acontece? A gente faz essa mudança via PR. E tentamos sempre manter essa consistência exatamente como nós trabalhamos no código. Vida e regra, pessoal. O negócio aqui é o seguinte. Trate as suas skills como código. E aí vai funcionar muito bem. E agora, para a gente finalizar aqui, eu queria passar na prática com vocês alguns itens desse aqui para que a gente consiga entender melhor. O primeiro deles a gente vai aqui dentro do nosso exemplo, que é uma skill chamada Dev Helper.

**[06:06]** Já fiz isso aqui pensando no fato de trazer más práticas, mas isso aqui inclusive é bem comum de se acontecer no dia a dia. Vou fechar aqui a minha barrinha de navegação e vamos abrir no nosso editor. Então veja só. Dev Helper, qual que é a minha descrição? Muito vaga, né? Ou seja, ajuda com código, ajuda com revisão, testes e outras coisas do dia a dia. Eu acho que está mais do que claro que basicamente o que foi pedido aqui, Se eu peço o Cloud para revisar, se eu peço o Cloud para implementar algo, para testar alguma coisa, a possibilidade dessa skill aqui ser triggada é muito grande, né?

**[06:52]** E aí o que vai acontecer? Basicamente, eu tenho aqui o corpo da minha skill. Repare que ela nem é tão grande assim, certo? Só que o primeiro ponto é que tem muitas coisas dentro de apenas um local, ou seja, ela tem que revisar código, ela tem que gerar teste, ela tem que gerar scaffolding, é muita coisa. O ideal neste caso aqui é o que? A gente começar a fazer essa separação de tal forma que... A parte de geração de scaffolding seja uma coisa, a parte de geração de teste seja outra coisa, a parte da revisão de código seja um outro local. E aí a gente começa a navegar em mares um pouquinho mais escuros, no qual a gente pode fazer que dentro dessa nossa skill, por exemplo, de revisão de código, a gente tenha a partir dela várias outras sub-skills.

**[07:48]** No qual existem as convenções específicas de cada camada. E aí eu faço uma skill chamar uma outra skill que verifica as convenções para então conseguir gerar o nosso resultado. Testes, as mesmas coisas. A gente tem muita convenção de teste. Eu poderia ter skills, a depender da granularidade que a gente está trabalhando, específicas para Unity Test, Integration Test, end-to-end test, vai depender muito de como realmente eu quero trabalhar e abordar isso aqui. Da mesma forma que o meu scaffold trabalha-se da mesma forma. Veja bem, eu tenho novos serviços, mas eu posso ter novos repositórios, novos serviços, novos controladores, novos testes, novos adapters e coisas nesse sentido.

**[08:40]** Só que, para cada um desses carinhas aqui, eu tenho as minhas próprias convenções. Eu tenho as convenções do meu framework que estão ainda acima das minhas próprias convenções. Então, repare que neste caso aqui, a gente acaba agrupando uma responsabilidade que não faz nem sentido estar em somente uma skill. Inclusive, se você quiser fazer um teste, a gente pode fazer algo mais ou menos nesse sentido aqui. Deixa eu só pegar o nome dela aqui. Vamos neste Cloud aqui. E vamos fazer o seguinte. Vá dentro da skill.

**[09:27]** Dev Helper. Após isso. Verifique em quais pedidos. Do dia a dia. Por exemplo. Essa skill. Dispararia. indevidamente. Me fale o motivo. E ao final. Exiba uma tabela. Vamos ver o que vai acontecer aqui. Bom, continuando. Vamos dar uma olhada aqui o que aquela me trouxe. Temos um problema central. Então, o que está faltando aqui? Está faltando os nossos 'do not use'. Acaba indo para sobreposições de skills um pouco mais especializadas, que é aquilo que a gente havia falado sobre a granularidade que a gente quer trabalhar.

**[10:19]** E aí, a gente tem aqui alguns pedidos. Então, me ajude a debugar esse erro. Provavelmente daria ali um falso positivo, refatorar uma função, escrever mensagem, olha só, fazer revisão. Tudo isso ele poderia disparar. Inclusive, ele faz um resumo dos 12 itens pedidos aqui, somente dois que realmente fazem parte ali do que ela deveria fazer. E aqui eu pedi o porquê de cada coisa, né? Conforme a gente já havia dito ali nas nossas best practices, descrição, muito abrangente. Skill faz um monte de coisa e não faz nenhuma muito bem. E tem aqui um item coringa, que é outras coisas do dia a dia de dev.

**[11:06]** Então, repare que até o próprio Cloud basicamente consegue entender aquilo que foi feito errado. E claro, você, enquanto desenvolvedor que está ali trabalhando com as suas skills, pode utilizar a ferramenta para ajudar no processo de criação. Voltando aqui, agora a gente vai falar da parte boa. Da coisa, né? Afinal de contas, mostrei a parte ruim, temos que mostrar também a parte boa. E aí aqui, galera, basicamente, eu compartilhei essa ideia de testes, tá? E criei um test generation. Então, na nossa skill aqui, veja bem, que eu já tenho uma descrição muito mais desenvolvida, tenho aqui os meus allowed tools, tá? E baseado nisso, eu tenho de novo, a presença dos meus passos a passo. Tenho a execução de um script. Vamos ver o que esse carinha aqui vai fazer. Então, test generator, primeiro passo: temos que achar os itens que estão sem testes. Para isso, temos aqui o script, que é um bash, que vai fazer uma busca determinística por itens relacionados a .test e .spec. Depois que ele tem essa lista, tenho a minha pequena convenção de time. Nota que ainda são itens bem pequenos, então, por isso, isso está dentro do corpo da skill. Conforme isso aqui cresce, obviamente, o que vai acontecer? Vai a todo momento gerar novos itens, novos dados e há a necessidade de jogar dentro

**[12:46]** de uma referência específica e linkar aqui dentro. E passo 3, baseando-se nos critérios que ele encontrou aqui, mais os critérios de boas práticas da convenção do time, eu vou, então, começar a criar o código-fonte do arquivo de fato, tá? Então, vamos lá. Vamos fazer aqui o seguinte. Vou navegar para o good. Vou executar aqui a minha skill, né? Mas, inclusive, deixa eu alterar aqui na aula também, porque está incorreto, né? Aí, eu vou fazer um reload das skills. Vamos ver se ela aparece aqui. Show de bola. Então, vamos testar dessa forma aqui mesmo, tá?

**[13:33]** Já vou invocar de forma direta. Óbvio, poderia também disparar ali pela minha descrição, Mas neste caso, apenas para demo, Fica mais simples a gente fazer desse jeito. Então, aguardando. E olha só, já temos testes aqui sendo produzidos, tá? Então, ela já conseguiu rodar. O script, identificar que esses carinhas aqui estavam sem itens de teste. Baseado nisso, ele já conseguiu escrever os nossos testes. Vamos dar uma olhada como é que ficou? Então, a gente tem aqui total carrinho e aplicar cupom. Se a gente der uma olhada aqui, temos o total carrinho, temos o item aqui de teste zero, quando o carrinho está vazio, quando os itens forem nulos, somar o preço, muito bom, e também somar as quantidades.

**[14:30]** E se a gente vem agora no aplicar cupom, aqui, quando a gente tem nenhum tipo de alteração, nesse caso aqui, o total 100, alteração de percentual, aplicar de fato o percentual e zerar quando é 100%. Então, batendo exatamente com aquilo que nós criamos de código. Usuário, temos buscar, salvar e o render. Então, vamos dar uma olhada aqui. Consultou. Olha só que interessante. Como aqui eu estou trabalhando com o banco de dados, ele já fez o meu mock, né? Então, ele já está utilizando, de certa forma, boas práticas, óbvio. E dentro da skill, eu poderia desenvolver essas boas práticas de forma muito mais assertiva, mas só para a gente conseguir entender o nível de boa prática, Aqui já está bem bacana.

**[15:28]** Depois, montou a query. Vamos ver aqui no salvar usuário. Mais uma vez, trabalhando com mock. Muito bacana. Aqui também, trabalhando com mock a nível de erro. E o render card, também trabalhando com mock. Ou seja, tudo bem legal e bem funcional. E a questão principal. Estamos utilizando aqui exatamente aquilo. que foi convenção dentro da nossa skill. Então, o contraste daquilo que eu havia passado para vocês é, de um lado, a gente tem uma skill totalmente desorganizada, que não segue nenhum nível que a gente havia conversado, e de outro, a gente tem um resultado já alinhado com as nossas expectativas.

**[16:22]** Parece, num primeiro momento, algo muito simplista, mas... Seguir esse passo a passo mental que a gente vem criando desde o início do nosso bate-papo, vai te trazer isso com o tempo, né? Uma facilidade enorme de criação, de exploração dessas ideias que podem virar skills, beleza? Então, é isso aí, galera.

---

← [Conectando skill ao mundo externo](../m01-skills/fc17-m01-a10-conectando-skill-ao-mundo-externo.md) · [Orquestração de Skills e subskills](../m01-skills/fc17-m01-a12-orquestracao-de-skills-e-subskills.md) →
