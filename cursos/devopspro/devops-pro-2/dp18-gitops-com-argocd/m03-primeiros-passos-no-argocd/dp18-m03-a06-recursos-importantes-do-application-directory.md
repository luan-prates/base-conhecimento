---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Primeiros passos no ArgoCD"
aula: 6
titulo: "Recursos Importantes do Application Directory"
duracao: "11:32"
status: transcrita
conteudo_id: 1069
video_id: "67b8485f-60e6-4faf-9376-7354d9ec98ec"
temas: []
---

# Recursos Importantes do Application Directory

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Primeiros passos no ArgoCD](dp18-m03-primeiros-passos-no-argocd.md)

← [Application Básico com Manifesto ( Directory )](../m03-primeiros-passos-no-argocd/dp18-m03-a05-application-basico-com-manifesto-directory.md) · [Application com Helm](../m03-primeiros-passos-no-argocd/dp18-m03-a07-application-com-helm.md) →

## Transcrição

**[00:00]** Bom, legal. Então agora vamos ver aqui outros recursos que eu posso ter no Application Directory. O primeiro nem é só do Application Directory. Quando você trabalhar com o Helm e com o Customize, você vai poder fazer também. Mas é um recurso de adicionar aqui informações na nossa Application. Pode ser ali uma informação de quem mantém esse projeto, de qual equipe ele faz parte e por aí vai. Então, para colocar informações extras, eu posso utilizar aqui o info. E aí eu posso colocar um conjunto de informações, sempre seguindo aqui o nome e o valor. Parecido ali com a configuração de Envy no manifesto do Kubernetes, no meu pod.

**[00:52]** Então aqui, por exemplo, eu vou botar projeto. E aí eu posso colocar curso de GitOps. E aí eu vou ter aqui mais informações sobre essa application. E é sempre bom colocar o máximo de informação possível. Você pode botar e-mail do setor responsável, quem desenvolveu, setor, grupo, unidade de desenvolvimento e por aí vai. de desenvolvimento e por aí vai. Quando eu abro aqui, se eu atualizar, eu não vou ver aqui a informação. Por quê? Porque ela fica aqui no detalhamento da minha application. Eu tenho aqui a minha application, beleza?

**[01:38]** E se eu vir aqui, ó, details, aqui embaixo eu tenho a informação. Eu posso também adicionar, é claro, labels. Eu posso vir aqui no metadado da minha aplicação e colocar labels como qualquer outro objeto do Kubernetes. Posso botar aqui, curso GitOps. E aí eu aplico, ele vai aplicar, adicionar também. E aí esse cara, ele já é diferente. Ele aparece aqui logo de cara lá. Quando eu crio aqui ou quando eu altero a minha application. Agora, um outro ponto também importante que eu posso fazer aqui na minha configuração do application Directory, utilizando o diretório, é adicionar recursividade.

**[02:30]** O que é isso, Fabrício? Quando eu defino aqui o repositório e o path, o diretório, ele vai aplicar todos os YAMLs que estão dentro desse diretório. Mas e se eu tiver ali uma aplicação muito complexa, estou gerenciando algo muito complexo, e dentro desse diretório tem subdiretórios com os meus arquivos? Aí eu tenho que habilitar a recursividade. E aí, para isso, antes deixa eu vir aqui no nosso projeto, ou melhor, no repositório onde eu tenho aqui a minha base de verdade e eu vou fazer o seguinte, eu vou selecionar aqui o conteúdo e eu vou criar um outro deployment, eu vou criar aqui outros componentes para serem gerenciados aqui pela application.

**[03:23]** E eu vou alterar separando aqui, ó, webcolor, certo? E aí eu vou colocar aqui. E eu vou criar um outro diretório chamado nginx. E aí eu vou criar aqui o deployment com o nginx. Botar aqui .yaml, certo? Vou colocar aqui. E aí eu vou fazer a alteração. O manifesto com o Nginx vai estar aí embaixo para facilitar vocês na hora de fazer essa simulação. Vou colocar aí embaixo para ficar mais tranquilo. Não precisa se preocupar aqui com essa criação. Mas aí eu venho aqui, ó, Nginx, OK. E aí eu tenho agora dois deployments.

**[04:11]** Aqui no caso, inclusive, aqui ficou esquisito. Vou botar aqui Nginx, ó, beleza. Organizei direitinho. E aí agora eu vou botar exemplo com subdiretório. Subdir, tá bom. Agora eu adiciono aqui, ok, commit and push. Beleza, subiu. Agora ele vai dar aqui um out of sync, né? Ele vai, se eu der um refresh aqui, ele vai dar um out of sync e aí quando eu sincronizar, vamos ver aqui o comportamento dele. Ele vai ver que eu tenho aqui os meus componentes, e na verdade eles nem existem mais. Olha aqui, ele mostra, olha, esses caras aqui não tem mais referência deles no repositório, porque eu mudei toda a estrutura de diretório.

**[05:07]** Eu poderia deletar eles aqui, vir aqui e deletar manualmente, certo? Ou eu posso fazer aqui um sync fazendo aqui um prune para ele deletar. Se eu sincronizar aqui, ele vai começar a deletar os componentes. Mas a gente vai ver mais sobre essa parte de sincronização depois. Eu quero que você foque aqui nos subdiretórios. Ele vai começar aqui a remover, certo? Mas eu quero, na verdade, que ele encontre esses subdiretórios e aplique o que está dentro dele. Então, para isso, eu vou vir aqui em source e eu vou mudar aqui adicionando directory, que eu estou utilizando o ferramental de diretório, e vou botar aqui o recurso, o uso recursivo.

**[06:00]** Fabrício, por que você não colocou o directory antes? Porque como não tinha nenhuma configuração específica do application directory, se ignorar não tem problema, ele vai utilizar a configuração padrão. Aqui agora, como eu estou definindo recursividade, a busca recursiva nos diretórios, eu preciso colocar. E de novo, não se liga aqui no prúnico eu fiz nada disso nessas dependências que eu vou explicar mais quando for falar sobre sincronização então agora não é o que interessa aqui é mostrar agora esse recurso de busca recursiva em subdiretórios, olha lá, out of sync, se eu der um sync aqui agora, synchronize, vamos ver, olha lá, ele vai criar tudo para mim, ele vai pegar e vai criar todos os recursos, o web page e também o Nginx, então consigo ver aqui, ele criando tudo, a parte de comunicação, olha só que maneiro, cara, é muito irado, né?

**[07:05]** Ele mostra aqui todos os serviços, todos os componentes, né, cara? Isso aqui, cara, essa visualização, o uso do Argo CD é muito irado, brother. Então aqui, ó, eu consigo acessar tanto o Nginx quanto o WebPage. Ó, eu posso pegar esse carinha aqui. Vamos ver aqui quem é esse aqui. Esse aqui eu acho que é o Indynex, né? É o Indynex. Ó lá, Indynex. E aí, aqui agora, eu tenho, né, aqui o meu ambiente. Ou melhor, a minha aplicação web color, certo? Ó lá, show de bola. Então, agora, o que eu vou fazer aqui? Beleza, eu tenho aqui agora a busca recursiva, ele vai fazer aqui o uso de recursividade para achar o diretório, mas, cara, mesmo com isso aqui, tendo essa recursividade, pode acontecer de eu não querer que certos arquivos sejam levados em consideração.

**[08:08]** Eu estou fazendo uma busca recursiva, mas eu posso ter dentro dos meus diretórios e subdiretórios, alguns arquivos ou diretórios que eu não quero que sejam considerados. E aí, ou eu posso também definir que eles devem ser considerados. Não considera nada, só inclui esses aqui. Então, para isso, eu vou utilizar o recurso de Include e Exclude. Aqui, utilizando o Exclude, eu estou excluindo certos arquivos ou diretórios. E aí, eu posso colocar dessa forma aqui, ó. Eu posso colocar, por exemplo, para ele ignorar o Nginx.

**[08:55]** E aí, dessa forma, eu vou botar aqui assim. Se eu aplicar novamente, beleza, configurou. O que vai acontecer? Out of sync, don't synchronize, ele vai ignorar o Nginx, olha lá, o Nginx está aqui com a lixeirinha, se eu sincronizar de novo, e aí eu vou botar aqui o prune, ele vai começar a excluir, olha lá, ele vai começar a remover os componentes que fazem parte do Nginx. Por quê? Porque eu falei, cara, exclui esses arquivos, não considera esses arquivos. Ou eu posso fazer o seguinte, eu posso botar aqui, na verdade, o include.

**[09:44]** E aí, já vai ser diferente diferente ele vai considerar só o enginex ele vai incluir só o enginex se eu sincronizar aqui de novo lá ele cria e ignora o web page lá ele ignorou se eu sincronizar aqui de novo, botando o prune, para ele limpar os componentes que não fazem parte, ele vai apagar a web page e vai deixar só o Nginx. Ou eu posso botar aqui para ele considerar os dois. E aí, para isso, eu vou abrir chaves aqui, vou botar uma vírgula e vou botar o webcolor para ele considerar o Nginx e o webcolor.

**[10:31]** Se eu aplicar aqui, você quer que seja considerado, o que você não quer que seja considerado. E aí você consegue refinar a configuração da sua Application no Argo CD para você criar o seu Deploy, criar os componentes da maneira correta e com o máximo de organização. Você consegue criar diretórios, subdiretórios, colocar informações e deixar aqui todo o seu fluxo de entrega o mais eficiente possível. Bom, então agora você já entendeu como criar application utilizando o directory.

**[11:20]** Agora, vamos ver como é que a gente faz para utilizar o Helm aqui para ser gerenciado, para criar releases e serem gerenciadas pelo Argo CD.

---

← [Application Básico com Manifesto ( Directory )](../m03-primeiros-passos-no-argocd/dp18-m03-a05-application-basico-com-manifesto-directory.md) · [Application com Helm](../m03-primeiros-passos-no-argocd/dp18-m03-a07-application-com-helm.md) →
