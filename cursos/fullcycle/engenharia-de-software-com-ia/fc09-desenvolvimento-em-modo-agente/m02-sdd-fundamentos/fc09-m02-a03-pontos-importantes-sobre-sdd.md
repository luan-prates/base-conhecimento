---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "SDD - Fundamentos"
aula: 3
titulo: "Pontos importantes sobre SDD"
duracao: "07:39"
status: transcrita
conteudo_id: 17767
video_id: "554af7a9-002b-4df1-8a2c-aa120c3fe687"
temas: []
---

# Pontos importantes sobre SDD

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [SDD - Fundamentos](fc09-m02-sdd-fundamentos.md)

← [3 níveis do SDD](../m02-sdd-fundamentos/fc09-m02-a02-3-niveis-do-sdd.md) · [Limites de SDD com Harness](../m02-sdd-fundamentos/fc09-m02-a04-limites-de-sdd-com-harness.md) →

## Resumo da plataforma

### Definição ainda em fluxo
Spec-Driven Development ainda não tem uma definição completamente estável. O termo está semanticamente difuso porque muita gente o reduz a um prompt mais detalhado, quando o ponto central é outro: usar especificações como artefatos estruturados para orientar geração de código com agentes de IA. Retomando a base já estabelecida sobre especificações, o avanço aqui está em separar uma instrução ad hoc de um artefato reutilizável e mais agnóstico. Essa distinção importa porque muda a forma de projetar, manter e reaproveitar o processo de geração.

### Prompt versus artefato de especificação
Um prompt pode, sim, funcionar como especificação em vários contextos. A diferença é que, em SDD, a especificação não deve existir apenas como texto colado no modelo, mas como estrutura persistente que pode ser reutilizada, refinada e combinada com outros mecanismos, como skills. Por isso existe uma zona cinzenta: semanticamente, quase tudo enviado ao LLM vira prompt, mas operacionalmente nem todo prompt tem o papel de artefato de engenharia. O valor do SDD está menos no nome dado à entrada e mais na disciplina de transformar instruções em ativos de desenvolvimento.

### Skills e mecanismos de execução
Retomando o uso de skills já mencionado anteriormente, elas continuam sendo instruções para o modelo, mas com mecanismos diferentes de carregamento e aplicação. Essa diferença operacional altera como o agente interpreta contexto, segue restrições e executa etapas do trabalho. Em outras palavras, duas entradas podem ser parecidas do ponto de vista semântico, mas muito diferentes do ponto de vista de controle e reprodutibilidade. É por isso que tratar tudo apenas como “prompt” pode esconder decisões importantes de arquitetura do processo.

### SDD não é geração mágica de software
SDD não significa escrever uma especificação e receber um sistema completo automaticamente. A geração de software envolve mudanças de produto, desvios arquiteturais, ajustes contínuos e integração entre partes que evoluem com o tempo. Em projetos maiores, esperar automação total tende a produzir frustração porque o processo real exige intervenção, revisão e recalibração frequentes. A especificação orienta a construção, mas não elimina a necessidade de engenharia ao redor dela.

### Automação parcial é o cenário realista
A aplicação mais consistente de SDD não depende de um fluxo 100% automático. Quando o sistema cresce, surgem correções não apenas na especificação, mas também no comportamento do agente e nas condições em que ele opera; esse ponto se conecta ao tema de Harness Engineering, aprofundado separadamente. O resultado prático é um ciclo iterativo: especificar, gerar, validar, ajustar o ambiente e gerar novamente. Esse modelo é menos espetacular que a promessa de “um Enter e o sistema sai pronto”, mas é muito mais compatível com software real.

### Especificação não resolve alinhamento sozinha
Ter uma boa especificação não garante que o agente de IA produzirá exatamente o software descrito. Entre intenção e execução existem problemas recorrentes de geração, interpretação e validação, que não desaparecem só porque a entrada está melhor escrita. A especificação melhora a direção do trabalho, mas não substitui mecanismos que assegurem aderência ao resultado esperado. Por isso, SDD está longe de resolver sozinho o problema completo de alinhamento entre o que foi pedido e o que foi implementado.

### O ambiente é parte da capacidade do agente
Um agente de IA depende de um ambiente favorável para transformar especificações em código útil. A analogia do melhor arquiteto do mundo sem papel, lápis ou software mostra o ponto essencial: capacidade intelectual sem ferramentas e mecanismos adequados não produz entrega. No contexto de desenvolvimento, ambiente significa contexto disponível, recursos de execução, formas de validação e meios de aplicar instruções com consistência. Sem isso, a qualidade da especificação encontra um teto operacional.

### Desenvolvimento autônomo vai além da especificação
Os desafios do desenvolvimento de software autônomo com IA não se esgotam na escrita da spec. Retomando a distinção introduzida antes entre especificação e mecanismos de controle, o sucesso depende também de como o agente se comporta, quais recursos ele acessa e como suas saídas são verificadas. A especificação ajuda a projetar principalmente o código, mas não determina sozinha o comportamento do sistema gerador. Essa separação evita a expectativa enganosa de que “full spec-driven” basta para garantir sucesso.

### Proximidade com one-shot não elimina a necessidade de estrutura
Resultados muito próximos de one-shot por feature já são possíveis em alguns cenários, inclusive com integração entre partes geradas. Isso mostra que SDD pode chegar muito longe quando combinado com um ambiente bem preparado e mecanismos adequados de execução. Ainda assim, esses bons resultados não invalidam os limites anteriores; eles apenas indicam que a automação melhora quando especificação e ambiente evoluem juntos. O ganho real vem da combinação entre artefatos bem definidos e condições operacionais favoráveis.

## Material complementar

### Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl

Martin Fowler

<https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html>

#### Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl 







 Birgitta Böckeler 



Birgitta is a Distinguished Engineer and AI-assisted delivery expert at Thoughtworks. She has over 20 years of experience as a software developer, architect and technical leader.      







This article is part of the series: Exploring Gen AI.  

15 October 2025   

I’ve been trying to understand one of the latest AI coding buzzword: Spec-driven development (SDD). I looked at three of the tools that label themselves as SDD tools and tried to untangle what it means, as of now. 

##### Definition 

Like with many emerging terms in this fast-paced space, the definition of “spec-driven development” (SDD) is still in flux. Here’s what I can gather from how I have seen it used so far: Spec-driven development means writing a “spec” before writing code with AI (“documentation first”). The spec becomes the source of truth for the human and the AI. 

GitHub: “In this new world, maintaining software means evolving specifications. […] The lingua franca of development moves to a higher level, and code is the last-mile approach.” 

Tessl: “A development approach where specs — not code — are the primary artifact. Specs describe intent in structured, testable language, and agents generate code to match them.” 

After looking over the usages of the term, and some of the tools that claim to be implementing SDD, it seems to me that in reality, there are multiple implementation levels to it: 


- Spec-first: A well thought-out spec is written first, and then used in the AI-assisted development workflow for the task at hand. 
- Spec-anchored: The spec is kept even after the task is complete, to continue using it for evolution and maintenance of the respective feature. 
- Spec-as-source: The spec is the main source file over time, and only the spec is edited by the human, the human never touches the code.  

All SDD approaches and definitions I’ve found are spec-first, but not all strive to be spec-anchored or spec-as-source. And often it’s left vague or totally open what the spec maintenance strategy over time is meant to be. 



##### What is a spec? 

The key question in terms of definitions of course is: What is a spec? There doesn’t seem to be a general definition, the closest I’ve seen to a consistent definition is the comparison of a spec to a “Product Requirements Document”. 

The term is quite overloaded at the moment, here is my attempt at defining what a spec is: 

A spec is a structured, behavior-oriented artifact - or a set of related artifacts - written in natural language that expresses software functionality and serves as guidance to AI coding agents. Each variant of spec-driven development defines their approach to a spec’s structure, level of detail, and how these artifacts are organized within a project. 

There is a useful difference to be made I think between specs and the more general context documents for a codebase. That general context are things like rules files, or high level descriptions of the product and the codebase. Some tools call this context a memory bank, so that’s what I will use here. These files are relevant across all AI coding sessions in the codebase, whereas specs only relevant to the tasks that actually create or change that particular functionality. 



##### The challenge with evaluating SDD tools 

It turns out to be quite time-consuming to evaluate SDD tools and approaches in a way that gets close to real usage. You would have to try them out with different sizes of problems, greenfield, brownfield, and really take the time to review and revise the intermediate artifacts with more than just a cursory glance. Because as GitHub’s blog post about spec-kit says: “Crucially, your role isn’t just to steer. It’s to verify. At each phase, you reflect and refine.” 

For two of the three tools I tried it also seems to be even more work to introduce them into an existing codebase, therefore making it even harder to evaluate their usefulness for brownfield codebases. Until I hear usage reports from people using them for a period of time on a “real” codebase, I still have a lot of open questions about how this works in real life. 

That being said - let’s get into three of these tools. I will share a description of how they work first (or rather how I think they work), and will keep my observations and questions for the end. Note that these tools are very fast evolving, so they might have already changed since I used them in September. 

##### Kiro 

Kiro is the simplest (or most lightweight) one of the three I tried. It seems to be mostly spec-first, all the examples I have found use it for a task, or a user story, with no mention of how to use the requirements document in a spec-anchored way over time, across multiple tasks. 

Workflow: Requirements → Design → Tasks 

Each workflow step is represented by one markdown document, and Kiro guides you through those 3 workflow steps inside of its VS Code based distribution. 

Requirements: Structured as a list of requirements, where each requirement represents a “User Story” (in “As a…” format) with acceptance criteria (in “GIVEN… WHEN… THEN…” format) 



Design: In my attempt, the design document consisted of the sections seen in the screenshot below. I only have the results of one of my attempts still, so I’m not sure if this is a consistent structure, or if it changes depending on the task. 



Tasks: A list of tasks that trace back to the requirement numbers, and that get some extra UI elements to run tasks one by one, and review changes per task. 



Kiro also has the concept of a memory bank, they call it “steering”. Its contents are flexible, and their workflow doesn’t seem to rely on any specific files being there (I made my usage attempts before I even discovered the steering section). The default topology created by Kiro when you ask it to generate steering documents is product.md, structure.md, tech.md. 



##### Spec-kit 

Spec-kit is GitHub’s version of SDD. It is distributed as a CLI that can create workspace setups for a wide range of common coding assistants. Once that structure is set up, you interact with spec-kit via slash commands in your coding assistant. Because all of its artifacts are put right into your workspace, this is the most customizable one of the three tools discussed here. 



Workflow: Constitution → 𝄆 Specify → Plan → Tasks 𝄇 

Spec-kit’s memory bank concept is a prerequisite for the spec-driven approach. They call it a constitution. The constitution is supposed to contain the high level principles that are “immutable” and should always be applied, to every change. It’s basically a very powerful rules file that is heavily used by the workflow. 

In each of the workflow steps (specify, plan, tasks), spec-kit instantiates a set of files and prompts with the help of a bash script and some templates. The workflow then makes heavy use of checklists inside of the files, to track necessary user clarifications, constitution violations, research tasks, etc. They are like a “definition of done” for each workflow step (though interpreted by AI, so there is no 100% guarantee that they will be respected). 



Below is an overview to illustrate the file topology I saw in spec-kit. Note how one spec is made up of many files. 



At first glance, GitHub seems to be aspiring to a spec-anchored approach (“That’s why we’re rethinking specifications — not as static documents, but as living, executable artifacts that evolve with the project. Specs become the shared source of truth. When something doesn’t make sense, you go back to the spec; when a project grows complex, you refine it; when tasks feel too large, you break them down.”) However, spec-kit creates a branch for every spec that gets created, which seems to indicate that they see a spec as a living artifact for the lifetime of a change request, not the lifetime of a feature. This community discussion is talking about this confusion. It makes me think that spec-kit is still what I would call spec-first only, not spec-anchored over time. 

##### Tessl Framework 

(Still in private beta) 

Like spec-kit, the Tessl Framework is distributed as a CLI that can create all the workspace and config structure for a variety of coding assistants. The CLI command also doubles as an MCP server. 



Tessl is the only one of these three tools that explicitly aspires to a spec-anchored approach, and is even exploring the spec-as-source level of SDD. A Tessl spec can serve as the main artifact that is being maintained and edited, with the code even marked with a comment at the top saying // GENERATED FROM SPEC - DO NOT EDIT. This is currently a 1:1 mapping between spec and code files, i.e. one spec translates into one file in the codebase. But Tessl is still in beta and they are experimenting with different versions of this, so I can imagine that this approach could also be taken on a level where one spec maps to a code component with multiple files. It remains to be seen what the alpha product will support. (The Tessl team themselves see their framework as something that is more in the future than their current public product, the Tessl Registry.) 

Here is an example of a spec that I had the Tessl CLI reverse engineer (tessl document --code ...js) from a JavaScript file in an existing codebase: 



Tags like @generate or @test seem to tell Tessl what to generate. The API section shows the idea of defining at least the interfaces that get exposed to other parts of the codebase in the spec, presumably to make sure that these more crucial parts of the generated component are fully under the control of the maintainer. Running tessl build for this spec generates the corresponding JavaScript code file. 

Putting the specs for spec-as-source at a quite low abstraction level, per code file, probably reduces amount of steps and interpretations the LLM has to do, and therefore the chance of errors. Even at this low abstraction level I have seen the non-determinism in action though, when I generated code multiple times from the same spec. It was an interesting exercise to iterate on the spec and make it more and more specific to increase the repeatability of the code generation. That process reminded me of some of the pitfalls and challenges of writing an unambiguous and complete specification. 



##### Observations and questions 

These three tools are all labelling themselves as implementations of spec-driven development, but they are quite different from each other. So that’s the first thing to keep in mind when talking about SDD, it is not just one thing. 

###### One workflow to fit all sizes? 

Kiro and spec-kit provide one opinionated workflow each, but I’m quite sure that neither of them is suitable for the majority of real life coding problems. In particular, it’s not quite clear to me how they would cater to enough different problem sizes to be generally applicable. 

When I asked Kiro to fix a small bug (it was the same one I used in the past to try Codex), it quickly became clear that the workflow was like using a sledgehammer to crack a nut. The requirements document turned this small bug into 4 “user stories” with a total of 16 acceptance criteria, including gems like “User story: As a developer, I want the transformation function to handle edge cases gracefully, so that the system remains robust when new category formats are introduced.” 

I had a similar challenge when I used spec-kit, I wasn’t quite sure what size of problem to use it for. Available tutorials are usually based on creating an application from scratch, because that’s easiest for a tutorial. One of the use cases I ended up trying was a feature that would be a 3-5 point story on one of my past teams. The feature depended on a lot of code that was already there, it was supposed to build an overview modal that summarised a bunch of data from an existing dashboard. With the amount of steps spec-kit took, and the amount of markdown files it created for me to review, this again felt like overkill for the size of the problem. It was a bigger problem than the one I used with Kiro, but also a much more elaborate workflow. I never even finished the full implementation, but I think in the same time it took me to run and review the spec-kit results I could have implemented the feature with “plain” AI-assisted coding, and I would have felt much more in control. 

An effective SDD tool would at the very least have to provide flexibility for a few different core workflows, for different sizes and types of changes. 

###### Reviewing markdown over reviewing code? 

As just mentioned, and as you can see in the description of the tool above, spec-kit created a LOT of markdown files for me to review. They were repetitive, both with each other, and with the code that already existed. Some contained code already. Overall they were just very verbose and tedious to review. In Kiro it was a little easier, as you only get 3 files, and it’s more intuitive to understand the mental model of “requirements > design > tasks”. However, as mentioned, Kiro also was way too verbose for the small bug I was asking it to fix. 

To be honest, I’d rather review code than all these markdown files. An effective SDD tool would have to provide a very good spec review experience. 

###### False sense of control? 

Even with all of these files and templates and prompts and workflows and checklists, I frequently saw the agent ultimately not follow all the instructions. Yes, the context windows are now larger, which is often mentioned as one of the enablers of spec-driven development. But just because the windows are larger, doesn’t mean that AI will properly pick up on everything that’s in there. 

For example: Spec-kit has a research step somewhere during planning, and it did a lot of research on the existing code and what’s already there, which was great because I asked it to add a feature that built on top of existing code. But ultimately the agent ignored the notes that these were descriptions of existing classes, it just took them as a new specification and generated them all over again, creating duplicates. But I didn’t only see examples of ignoring instructions, I also saw the agent go way overboard because it was too eagerly following instructions (e.g. one of the constitution articles). 

The past has shown that the best way for us to stay in control of what we’re building are small, iterative steps, so I’m very skeptical that lots of up-front spec design is a good idea, especially when it’s overly verbose. An effective SDD tool would have to cater to an iterative approach, but small work packages almost seem counter to the idea of SDD. 

###### How to effectively separate functional from technical spec? 

It is a common idea in SDD to be intentional about the separation between functional spec and technical implementation. The underlying aspiration I guess is that ultimately, we could have AI fill in all the solutioning and details, and switch to different tech stacks with the same spec. 

In reality, when I was trying spec-kit, I frequently got confused when to stay on the functional level, and when it was time to add technical details. The tutorial and documentation also weren’t quite consistent with it, there seem to be different interpretations of what “purely functional” really means. And when I think back on the many, many user stories I’ve read in my career that weren’t properly separating requirements from implementation, I don’t think we have a good track record as a profession to do this well. 

###### Who is the target user? 

Many of the demos and tutorials for spec-driven development tools include things like defining product and feature goals, they even incorporate terms like “user story”. The idea here might be to use AI as an enabler for cross-skilling, and have developers participate more heavily in requirements analysis? Or have developers pair with product people when they work on this workflow? None of this is made explicit though, it’s presented as a given that a developer would do all this analysis. 

In which case I would ask myself again, what problem size and type is SDD meant for? Probably not for large features that are still very unclear, as surely that would require more specialist product and requirements skills, and lots of other steps like research and stakeholder involvement? 



###### Spec-anchored and spec-as-source: Are we learning from the past? 

While many people draw analogies between SDD and TDD or BDD, I think another important parallel to look at for spec-as-source in particular is MDD (model-driven development). I worked on a few projects at the beginning of my career that heavily used MDD, and I kept being reminded about that when I was trying out the Tessl Framework. The models in MDD were basically the specs, albeit not in natural language, but expressed in e.g. custom UML or a textual DSL. We built custom code generators to turn those specs into code. 



Ultimately, MDD never took off for business applications, it sits at an awkward abstraction level and just creates too much overhead and constraints. But LLMs take some of the overhead and constraints of MDD away, so there is a new hope that we can now finally focus on writing specs and just generate code from them. With LLMs, we are not constrained by a predefined and parseable spec language anymore, and we don’t have to build elaborate code generators. The price for that is LLMs’ non-determinism of course. And the parseable structure also had upsides that we’re losing now: We could provide the spec author with a lot of tool support to write valid, complete and consistent specs. I wonder if spec-as-source, and even spec-anchoring, might end up with the downsides of both MDD and LLMs: Inflexibility and non-determinism. 

To be clear, I’m not nostalgic about my MDD experience in the past and saying “we might as well bring that back”. But we should look to code-from-spec attempts in the past to learn from them when we explore spec-driven today. 

##### Conclusions 

In my personal usage of AI-assisted coding, I also often spend time on carefully crafting some form of spec first to give to the coding agent. So the general principle of spec-first is definitely valuable in many situations, and the different approaches of how to structure that spec are very sought after. They are among the top most frequently asked questions I hear at the moment from practitioners: “How do I structure my memory bank?”, “How do I write a good specification and design document for AI?”. 

But the term “spec-driven development” isn’t very well defined yet, and it’s already semantically diffused. I’ve even recently heard people use “spec” basically as a synonym for “detailed prompt”. 

Regarding the tools I’ve tried, I have listed many of my questions about their real world usefulness here. I wonder if some of them are trying to feed AI agents with our existing workflows too literally, ultimately amplifying existing challenges like review overload and hallucinations. Especially with the more elaborate approaches that create lots of files, I can’t help but think of the German compound word “Verschlimmbesserung”: Are we making something worse in the attempt of making it better?  





latest article (Oct 13): 

Are Harnesses Worth the Cost?  



previous article: 

Anchoring AI to a reference application  



next article: 

Assessing internal quality while coding with an agent

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior, a gente estava falando desses três níveis, né? E aqui é o artigo onde ela acabou falando sobre a SDD, né? Então, eu recomendo que vocês deem ali uma olhada. Então, o nome dela é Bichita Bocler. Eu não sei pronunciar, me desculpa, hein? Mas ela é da ThoughtWorks, ela fez a publicação no artigo falando sobre a SDD e... Uma coisa importante que ela coloca, pelo menos especificamente nesse artigo, é que a definição de spec-driven development é algo que está em fluxo. E o que isso significa? Porque o que ela fala? Spec-driven development não é algo bem definido ainda e ele está semanticamente diffuso. O que isso significa?

**[00:53]** Muitas pessoas estão ainda... ela vê muitas pessoas falando disso como uma especificação básica, como se fosse um prompt mais detalhado. Porque existe uma confusão, galera, muito grande entre... Se eu fizer um prompt detalhado, esse prompt pode ser uma especificação do que vai ser feito no software. Concorda comigo? Então, um prompt, ele parece, ou muitas vezes, ele não deixa de ser... uma especificação. Agora, quando a gente está falando em spec-driven development, é que essas especificações, elas não sejam necessariamente apenas um prompt onde você, sei lá, dá um ctrl-c, ctrl-v e etc. Ele seja realmente algo estruturado, ele seja algo muito mais, às vezes, mais agnóstico, como se fosse um artefato realmente, que ele vai ser sempre reutilizável.

**[01:55]** Eu acho que a grande sacada, e eu entendo o que ela quer dizer claramente, é que se tudo que a gente manda para o modelo acaba entrando como se fosse um prompt, então o processo de geração da documentação acaba sendo um prompt que vai ser gerado. Então, gera uma ambiguidade até que ponto o que a gente utiliza, o artefato que a gente utiliza para gerar a documentação mandando para o LLM... não deixa simplesmente de ser um prompt, porque isso é verdade. Mas, falando no contexto de SDD, a ideia e o ponto principal é que o código que é gerado através de uma especificação, o código é gerado a partir de uma especificação utilizando agentes de A.

**[02:43]** Como você quer encarar se o que você está mandando para o LLM é um prompt, semanticamente falando, ou é um conjunto... de artefatos, baseado em skills e coisas desse tipo pra fazer essa geração, aí é algo mais ambíguo, e aí eu acho que cada pessoa... pode ter a sua opinião, né? Ou seja, pode ser algo um pouco mais purista, ou seja, tudo é um prompt, mas ao mesmo tempo a gente sabe que a gente tem tecnologias, a gente tem recursos, sei lá, como skills, que não deixam de ser instruções, como prompts, mas elas possuem mecanismos diferentes para serem carregados e serem seguidos. Então, eu acho que essa aí que é a grande diferença, tá? Agora, alguns pontos importantes que eu queria trazer aqui para você, tá?

**[03:33]** SpecDriven não é mágica. Tem muita gente que pensa, olha, eu vou gerar especificação e ele vai gerar todo o meu código. Outra coisa também é que SpecDriven não precisa ser algo 100% automatizado. Muita gente acha também que você vai chegar e vai dar um Enter de um lado e o sistema inteiro vai sair pronto do outro. Existem muitas complexidades ao longo do software. O software, ele muda ao longo do tempo. Às vezes, as decisões arquiteturais que a gente tem, elas desviam ao longo do tempo. Às vezes, o nosso produto, ele muda drasticamente. Ou seja, você vai ter que fazer ajustes o tempo todo. Quando a gente começar a falar sobre Harness Engineering, a gente vai ver que esses ajustes que a gente vai fazer não são só na especificação, mas no próprio...

**[04:26]** Processo de comportamento do modelo. Então, ele não precisa e ele não deve, na minha opinião, ser um processo 100% automático quando você principalmente vai desenvolver um projeto grande. Um outro ponto aqui, claro, é que o spec-driven por si só, ele está muito longe de resolver os problemas recorrentes no processo de geração de código e validação feitos para alinhar. E eu vou falar um pouco mais disso para vocês aqui na frente, mas o ponto é, não é porque eu tenho uma especificação que eu vou conseguir fazer com que o agente de IA gere o software exatamente como ele está ali na especificação. E esse motivo é muito claro, porque o agente de IA precisa de um ambiente favorável para que gerar essa especificação seja necessário.

**[05:17]** Vamos imaginar que eu tenho, sei lá... O melhor arquiteto do mundo. E eu não dou nenhum software e nem papel e nem lápis ali ou qualquer coisa para ele criar o projeto de um prédio. Ele pode ser o cara mais inteligente do mundo, mas se você não der ferramentas e mecanismos para ele conseguir fazer o trabalho dele, ele não vai conseguir fazer. Então, esse aí é um ponto super importante. E o ponto em... Interessante aqui também, que é importante, é que os desafios encontrados para desenvolvimento de software autônomo com IA vão além da especificação. Então, tem muita gente falando, olha, eu estou indo full spec-driven, eu só estou trabalhando com spec-driven e etc.

**[06:05]** Então, novamente, somente a especificação em si não vai garantir o sucesso do software. Então, esse aí eu acho que é o ponto importante. Agora, o SDD vai nos ajudar a projetar principalmente o código, mas não necessariamente o comportamento. Então, fica ligado nesses aspectos. Tem muita gente, muito ruído falando. SDD é o cara, você gera a documentação, do outro lado sai o software. A coisa não é tão dessa forma, mas a gente vai ver ao longo do tempo como que a gente pode trabalhar e evoluir. E vai ter um bocado de coisa que vai facilitar que a gente chegue muito perto disso, Tá? Muito perto disso. Ultimamente, As coisas que eu tenho feito, Eu tenho conseguido ter resultados, assim, fantásticos, Já consegui desenvolver softwares quase ali com one shot Para cada feature e elas sendo integradas, Então isso aí não vai ser novidade, talvez até no momento que você esteja Assistindo e aprendendo mais aqui nesse vídeo. Agora, O grande ponto é que é importante a gente Entender essa diferença entre o ambiente e o SDD.

**[07:21]** Uma coisa é especificação, outra coisa é como a gente vai se comportar. Beleza? Próximo vídeo, A gente vai falar especificamente dessa zona cinzenta para que a gente Tente aqui filosofar um pouco em relação aos limites do Spec-Driven Development. Então, vamos nessa.

---

← [3 níveis do SDD](../m02-sdd-fundamentos/fc09-m02-a02-3-niveis-do-sdd.md) · [Limites de SDD com Harness](../m02-sdd-fundamentos/fc09-m02-a04-limites-de-sdd-com-harness.md) →
