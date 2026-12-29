---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Gerenciamento de Configuração"
aula: 7
titulo: "ConfigMap - Definindo por valor"
duracao: "07:12"
status: transcrita
conteudo_id: 681
video_id: "95d2d2ed-e596-476f-b488-4bebd78e0073"
temas: []
---

# ConfigMap - Definindo por valor

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Gerenciamento de Configuração](dp06-m06-gerenciamento-de-configuracao.md)

← [ConfigMap - Definindo por referência](../m06-gerenciamento-de-configuracao/dp06-m06-a06-configmap-definindo-por-referencia.md) · [Secrets - Introdução](../m06-gerenciamento-de-configuracao/dp06-m06-a08-secrets-introducao.md) →

## Transcrição

**[00:00]** Para a gente trabalhar com o config map aqui por valor, eu vou fazer o seguinte, eu vou mudar aqui as chaves desse meu config map aqui dos valores, certo? E eu vou colocar assim, app name, sei lá, config. Vou botar um config aqui no final, certo? Deixa eu pegar aqui, e aí eu vou colocar aqui, e vou colocar aqui também, certo? vou colocar aqui e vou colocar aqui também certo então eu vou executar aqui o kubectl delete menos f para deletar todos esses manifestos certo e vou botar aqui os dois aqui ele vai deletar aqui tanto o config map quanto o deploy que eu já vou criar eles de novo, certo? E eu vou executar aqui, kubectl apply, menos f botando aqui o diretório, e ele vai criar aqui tudo de novo pra mim.

**[00:53]** Se eu colocar aqui, kubectl get pods, ele tá criando aqui, ou melhor, já criou. Se eu der um refresh aqui, ele vai mostrar os valores defaultss que ele pega lá do arquivo env porque porque como eu tô trabalhando aqui com referência e as chaves são diferentes ele vai pegar ali vai setar exatamente como tá aqui app name config app version config e app author config. Então, não vai funcionar. Certo? E pra fazer agora a configuração correta, eu não posso mais referenciar só o config map. Eu tenho que setar os valores aqui no meu manifesto. E pra fazer isso, eu vou alterar esse cara aqui e eu vou especificar aqui o meu env, né?

**[01:47]** Que eu vou trabalhar com variável de ambiente. E aí eu vou colocar aqui o name e aí o nome da configuração, né? Que no caso aqui é o app name, sem o config. Eu vou copiar daqui, né? Para ficar mais fácil. Só tiro aqui o config. E aí eu vou mudar o que vou mudar o value deixa eu botar aqui de novo e aí eu coloco o value só que ao invés de colocar simplesmente o valor aqui eu vou falar o seguinte eu vou botar aqui o value ele vai vir então eu utilizo o value from e aí eu coloco aqui que ele vai vir do config map key half, ou seja, eu vou referenciar aqui o valor de um config map utilizando aqui o nome do config map que vai ser o app config, certo?

**[02:39]** E aí eu vou colocar a chave que eu vou utilizar, que no caso vai ser aqui o app name config. Dessa forma aqui, certo? Então eu vou fazer isso aqui para todo o resto. Vou copiar aqui, certo? Coloco aqui, aqui também, certo? E aqui no caso eu só vou mudar. Vai ser o app.config. Cadê? Está aqui. Vai ser aqui também. Aqui no caso eu vou tirar o config aqui do nome. Aqui no caso vai ser o app.autoconfig. Dessa forma aqui. E aí eu venho dessa forma aqui também opa aqui não que eu mantenho quase que eu erro aqui né e agora o que que eu vou fazer eu vou atualizar vou um apply aqui o app config vai estar unchanged aqui o pod vai estar configurado para trocar é agora que o pode ele vai estar aqui ó criando deixa ele terminar demora aqui um pouquinho para fazer a troca e terminar aqui quanto isso a gente já pode aqui está também o enquanto ainda está com a aplicação exemplo aqui já começou a rodar provavelmente ele pode estar com um cache aqui deixa eu pegar aqui e atualizar aqui, olha lá aqui pegou, aplicação config map 4.0 Fabrício Veronese então, eu posso fazer por

**[04:21]** referência, caso aqui as chaves sejam iguais aos valores que eu preciso passar, as chaves que eu preciso passar no parâmetro de configuração da aplicação, ou eu posso utilizar aqui referenciando apenas o valor do config map para poder colocar aqui o parâmetro que eu quiser o valor ali a chave que eu quiser certo então tem essas duas formas de configurar legal essa configuração aqui do config map já ajuda muito você consegue mudar e os parâmetros a qualquer momento um detalhe muito importante é o seguinte vamos dizer que eu mude aqui eu vou botar aplicação config map 2. Se eu der um apply aqui, olha lá.

**[05:08]** Eu mudei o parâmetro aqui de configuração, mas ele não atualiza automaticamente aqui para mim. Está vendo? A aplicação config map, ele não pega aqui o 2. Se eu quiser que ele pegue, eu tenho que recriar esse cara. Porque a aplicação já carregou já tem lá os parâmetros determinados então se eu mudar o parâmetro de configuração eu tenho que fazer o depósito de novo não tem que atualizar ali o meu pode se eu viro aqui ó quando você ter ele get pode e eu pegar aqui o meu pode deletar o bcpr de it pode deletar, kubectl delete pod, deletar esse cara, ele vai começar a criar de novo, e aí eu vou conseguir ver a atualização, ele ainda está deletando, deixa eu dar um ctrl c aqui, kubectl get pod, já está até rodando, se eu clicar aqui, agora ele carregou de novo, então é importante ter em mente que quando você faz alteração no config map ele não faz atualização automaticamente tem ferramentas que te ajudam nesse processo mas mesmo assim é bom tomar cuidado com isso certo então fica de olho quando você mudar os valores do config map tem que replicar ali na aplicação.

**[06:25]** Mas tem também um ponto muito importante. Aqui é muito legal, eu consigo criar um ponto único de configuração da minha aplicação, mas tem um detalhe, os valores aqui do config map ficam aqui expostos, eu consigo acessar a qualquer momento. ficam aqui expostos eu consigo acessar a qualquer momento o importante é em casos que você tem ali um dado sensível você trabalhar de alguma forma que aplicação consiga pegar os valores mas na não seja de qualquer pessoa que consiga ver é aí que entra o outro recurso do Kubernetes, que é o Secret, onde eu consigo armazenar aqui as informações sem que fique diretamente exposto para qualquer pessoa acessar.

---

← [ConfigMap - Definindo por referência](../m06-gerenciamento-de-configuracao/dp06-m06-a06-configmap-definindo-por-referencia.md) · [Secrets - Introdução](../m06-gerenciamento-de-configuracao/dp06-m06-a08-secrets-introducao.md) →
