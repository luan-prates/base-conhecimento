---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Gerenciamento de Configuração"
aula: 5
titulo: "ConfigMap - Criação"
duracao: "09:01"
status: transcrita
conteudo_id: 679
video_id: "807cfda4-baa9-4e33-9f19-b24272fca561"
temas: []
---

# ConfigMap - Criação

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Gerenciamento de Configuração](dp06-m06-gerenciamento-de-configuracao.md)

← [ConfigMap - Introdução](../m06-gerenciamento-de-configuracao/dp06-m06-a04-configmap-introducao.md) · [ConfigMap - Definindo por referência](../m06-gerenciamento-de-configuracao/dp06-m06-a06-configmap-definindo-por-referencia.md) →

## Transcrição

**[00:00]** Bom, vamos lá. Então vamos criar aqui o nosso config map. O primeiro comando que eu quero mostrar para você é o kubectl get config map. Ele vai retornar os config maps que eu tenho aqui no meu cluster kubernetes. No caso aqui, ele mostra o certificado do cluster kubernetes, mas eu não vou utilizar ele, certo? E vamos criar aqui os nossos config maps eu vou mostrar as duas formas a forma imperativa com linha de comando e também com o manifesto para criar aqui com linha de comando eu vou utilizar o kubectl create config map então vou colocar aqui o comando de criar com o tipo de objeto que eu vou criar, que no caso é o config map, e vou colocar o nome do config map, que vai ser o app config.

**[00:51]** Certo? Depois que eu especifico o nome aqui do meu config map, eu vou passar aqui o from literal. Eu vou passar aqui o parâmetro from literal, falando o seguinte, olha, a partir desse elemento chave valor que eu tô te passando você vai armazenar nesse config map então eu vou ter vários from literal aqui eu posso utilizar arquivo posso depois eu vou mostrar como fazer isso aqui eu posso pegar aqui from literal e aí eu vou pegar aqui os valores eu vou pegar aqui da minha colinha aqui direto do meu parâmetro aqui o app name o version e o autor para não dar ruim então eu dou aqui um igual e coloca a aplicação config map certo e aqui no caso eu criei a aplicação config map, só com esse parâmetro aqui.

**[01:47]** Se eu vir aqui, cubectl get config map, está lá. Eu tenho aqui o app config e se eu executar aqui, cubectl describe config map app config tá lá ó eu tenho aqui ó a informação do meu config map tem aqui ó o app name aplicação config map eu tenho a chave e o valor você percebe que com config map eu consigo visualizar o valor então ele não deve ser utilizado para dados sensíveis vamos deletar ele aqui certo vou vir aqui ó cubctl delete config map certo e coloco aqui o nome ele vai deletar para mim o config map e como eu disse eu posso colocar vários valores, elementos, chave e valor, e eu posso utilizar um arquivo também como valor.

**[02:47]** Vou ver aqui, eu tenho aqui o deployment, mas eu vou fazer o seguinte. Eu vou executar aqui um echo arquivo teste, certo? E vou colocar aqui em arquivo.config, por exemplo. Vamos colocar aqui. E eu vou botar aqui o seguinte novamente eu vou executar kubectl create config map certo e vou colocar aqui from literal certo e vou especificar aqui o elemento chave valor eu vou colocar aqui é dois desses carinhas aqui certo botar aqui o app name e aí eu vou botar a aplicação teste certo from literal mesma Então, teste, certo? From literal, mesma coisa.

**[03:47]** Aqui, no caso, pegando o app version. Coloco aqui. E aí, eu vou botar aqui, sei lá, 4.0. Vai dessa forma. E eu posso botar aqui também, from file. E aí, eu coloco o arquivo que no caso é o arquivo.config, se eu executar ele cria o meu arquivo aqui ou melhor, o meu config map e se eu executar, kubectl describe config map app config executo, olha só que legal, ele mostra o app version 4.0 o nome do arquivo e coloca como a chave e o conteúdo como valor e aí eu tenho aqui o arquivo config e o app name pô Fabrício mas onde é que eu vou utilizar o arquivo como config map você pode utilizar ele quando você precisa realmente de um arquivo de configuração em uma aplicação específica que você quer rodar no kubernetes como por exemplo arquivo de configuração do prometeu você precisa de arquivo de configuração para o prometeu e aí você pode criar esse arquivo dentro de um config map e utilizar ele como um volume na sua configuração do Prometheus.

**[05:07]** A gente vai fazer isso mais na frente quando falar sobre volume, mas é só para você saber que dá para fazer isso também. Então, se você não tiver como correr do uso de arquivo numa aplicação, numa necessidade da aplicação, você pode fazer isso. Você consegue pegar essas configurações e colocar no config map e utilizar da forma que você quiser como variável de ambiente ou como arquivo que é o que você vai ver depois eu posso colocar aqui vários valores essa é a forma imperativa de criar vamos ver agora com o manifesto como armazena aqui sempre elemento chave valor no meu manifesto vai ter isso também então eu vou fazer o seguinte eu vou deletar aqui cubctl delete config map certo app config para matar esse cara e a gente vai criar agora o manifesto beleza vou subir aqui eu vou até fazer o seguinte, eu vou colocar ele aqui em cima, vou fazer o seguinte, vou criar um outro arquivo aqui, melhor, config map.yml, certo? E para criar o manifesto do config map, eu vou utilizar aqui a mesma estrutura que a gente sempre utiliza, api version, certo? botar aqui v1-kind eu vou declarar como config map certo? e aqui eu defino o nome pelo name, app config, certo?

**[06:49]** E diferente dos outros objetos que a gente utilizou até agora, esse cara é uma exceção, ele não tem um spec. Como ele trabalha com elementos chave valor para armazenar dados, eu vou utilizar aqui o data. E aí eu vou colocar aqui em seguida os elementos chave valor que eu quero declarar então eu posso pegar aqui pegar aqui na colinha que esse certo e aqui o app autor beleza são esses três que eu vou definir e aí eu coloco aqui por exemplo a vai ser 4.0.

**[07:50]** E aqui o autor vou botar Fabrício Veronese. Dessa forma aqui. Certo? E aí aqui eu declarei o meu config map. Utilizando aqui a forma declarativa. Utilizando o manifesto. Se eu executar aqui. Kubectl. Apply. Menos F. Config map. Olha lá. Ele cria para mim. declarativo utilizando o manifesto se eu executar aqui, kubectl apply-f config map ele cria para mim se eu executar kubectl get config map ele aparece aqui e eu posso executar o kubectl describe config map app config app config ele vai mostrar aqui o app autor, Fabrício Veronese, app name, aplicação config map, app version 4.0. Então, consegui aqui montar o meu config map utilizando a forma imperativa e também a forma declarativa. Agora, eu preciso vincular as configurações, os valores que eu coloquei aqui no config map no meu manifesto. E eu tenho duas formas de fazer isso. Eu posso fazer por valor ou por referência. Eu vou mostrar as duas formas para você agora.

---

← [ConfigMap - Introdução](../m06-gerenciamento-de-configuracao/dp06-m06-a04-configmap-introducao.md) · [ConfigMap - Definindo por referência](../m06-gerenciamento-de-configuracao/dp06-m06-a06-configmap-definindo-por-referencia.md) →
