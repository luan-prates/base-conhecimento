---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Jenkins"
modulo: "Módulo Jenkins"
aula: 7
titulo: "Criando a Pipeline"
duracao: "03:42"
status: transcrita
conteudo_id: 213
video_id: "a954bed0-8692-430b-b1a1-8e2528833258"
temas: []
---

# Criando a Pipeline

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Jenkins](../dp08-jenkins.md) › [Módulo Jenkins](dp08-m01-modulo-jenkins.md)

← [Preparando o repositório Git](../m01-modulo-jenkins/dp08-m01-a06-preparando-o-repositorio-git.md) · [Jenkinsfile](../m01-modulo-jenkins/dp08-m01-a08-jenkinsfile.md) →

## Transcrição

**[00:00]** Bom, agora que eu tenho o meu projeto aqui criado, eu vou criar minha pipeline no Jenkins. Para isso eu volto lá no meu Jenkins, vou criar aqui um novo job, pede logo, catálogo e vou clicar aqui em pipeline, já que eu estou criando a pipeline, dou ok. Vou aqui embaixo em Git Project, eu vou colocar a minha URL do GitHub e aqui embaixo eu tenho a opção de escolher Pipeline Script onde eu coloco o script da Pipeline aqui nessa caixa de texto aqui utilizando a linguagem Groove ou eu posso utilizar um arquivo de Pipeline meu repositório. Eu tendo a sempre escolher utilizar o do repositório. Por que isso? Porque o meu projeto ele evolui. Consequentemente a minha pipeline vai evoluir junto com o projeto. Fazendo dessa forma eu tenho um histórico de evolução da minha pipeline. Se eu colocar aqui em pipeline script a minha pipeline vai ficar configurado aqui no Jenkins e sempre que eu alterar eu não tenho como colocar isso num histórico eu não tenho subversionado eu até posso subversionar copiando e colando mas de sentido coloca aqui pra usar o do teu repositório que vai dar bom utiliza aqui ó meu gerenciador de conteúdo vai ser o git eu vou colocar o meu repositório aqui também pede logo catálogo não preciso de

**[01:40]** credencial porque esse repositório está aberto e vai pegar aqui da branch master e utilizar a branch master para compilar e o arquivo vai ser o djents file beleza vou salvar aqui se eu rodar esse cara agora criado ele vai executar e vai dar erro porque porque não tem ainda o meu Jenkins file lá ó aqui não achou meu Jenkins file eu vou colocar lá no meu repositório um Jenkins file aqui de exemplo só pra gente testar ver se está ok. Vou criar Jenkins file, vou colocar aqui, pode deixar quieto aqui por enquanto que eu vou explicar em seguida. Beleza, vou fazer aqui um commit Jenkins file incluindo Jenkins file ou Jenkins file ou vai aqui comitar beleza tá subindo aqui eu tô comentando direto na master mas você vai fazer isso com o request ou com features, sem problema, agora vou vir aqui e vou rodar de novo se eu entrar aqui no meu build, entro aqui no console, olha lá, executou aqui, printou aqui, teste assim como está na minha pipeline.

**[03:29]** Então beleza, está funcionando aqui o inicial, a configuração inicial da minha pipeline, já mostrou até o resultado. Vamos entender agora como construir a pipeline com o gents file.

---

← [Preparando o repositório Git](../m01-modulo-jenkins/dp08-m01-a06-preparando-o-repositorio-git.md) · [Jenkinsfile](../m01-modulo-jenkins/dp08-m01-a08-jenkinsfile.md) →
