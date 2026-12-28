---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "OWASP 10, Segurança de APIs e Secret Management (Vault)"
modulo: "Gestão de Credenciais e Segredos"
aula: 5
titulo: "Lab: Primeiros Passos no Vault"
duracao: "11:58"
status: transcrita
conteudo_id: 19031
video_id: "b4573e8b-af43-4e78-b624-59bb00c02d0f"
temas: []
---

# Lab: Primeiros Passos no Vault

[Full Cycle 4.0](../../00-full-cycle-4.md) › [OWASP 10, Segurança de APIs e Secret Management (Vault)](../f429-owasp-10-seguranca-de-apis-e-secret.md) › [Gestão de Credenciais e Segredos](f429-m04-gestao-de-credenciais-e-segredos.md)

← [Conhecendo o HashiCorp Vault](../m04-gestao-de-credenciais-e-segredos/f429-m04-a04-conhecendo-o-hashicorp-vault.md) · [Lab: SSH com One-Time Password](../m04-gestao-de-credenciais-e-segredos/f429-m04-a06-lab-ssh-com-one-time-password.md) →

## Transcrição

**[00:00]** Então, estamos aqui no nosso primeiro laboratório, galera. Estamos aqui na tela da HashCorp, na tela de download do Vault, aqui as instruções para instalar o Vault. Aqui eu não vou mostrar para vocês como que é a instalação, porque eu já fiz na minha máquina aqui, tá? No meu caso eu estou usando o Linux, então foram só esses comandinhos aqui que eu tive que executar para poder... Vou deixar maior aqui pra vocês verem. Então só tive que executar esses três comandos aqui pra baixar, pra fazer assinatura e depois pra instalar necessariamente o Vault aqui no meu Ubuntu, tá? Se vocês estiverem usando Windows ou Mac, também tá aqui as orientações pra fazer o download e a instalação, tá? Acredito que vai ser simples aí pra vocês. Qualquer coisa, acho que vale deixar aí em algum campo de comentário se tá complicado nessa...

**[00:56]** que a gente pode fazer algum vídeo falando sobre isso tá mas basicamente é só executar esses três comandos aqui no terminal do linux no meu caso foi isso é vamos lá como eu falei pra vocês o meu já está instalado então a única coisa que eu preciso fazer eu tô no terminal comum aqui na minha máquina é eu só preciso dar o seguinte comando tá vault server menos dev que aí a gente determina que ele vai subir em modo desenvolvedor aqui a gente vai colocar menos dev novamente que é um argumento root traço token traço id E eu vou colocar esse token como pass.

**[01:52]** Então basicamente eu estou criando o vault, subindo o vault em modo dev. E aí eu estou determinando que dentro do modo dev aqui o token do root vai ser pass. basicamente é isso tá bom então pra vocês verem como é simples é nesse modo aqui o voucher já está rodando é ele está rodando aqui ó é vocês podem ver que nem o esporte da exportar aqui há uma variável de ambiente que é o local que está rodando aqui tá rodando no local host aqui no meu na minha porta na porta 8200 deixa eu abrir aqui um outro terminal pra vocês verem a conexão do vault.

**[02:40]** Vou vir aqui, copiar, eu vou vir aqui colar. Então eu exportei uma variável de ambiente aqui e eu vou simplesmente fazer aqui, opa, vault, vault login. Aí aqui o password vocês não vão ver, o token aqui vocês não vão ver, mas é o pass. Então, legal, ó, tô autenticado aqui no Vault, no Vault Server, rodando em modo desenvolvedor. É importante sempre frisar pra vocês que a gente tá rodando em modo desenvolvedor, tá? Então, a gente já tá aqui pela CLI. Deixa eu puxar pra vocês aqui e a gente faz um teste também na interface gráfica do Vault. Então, pronto, puxei aqui o navegador pra gente aqui.

**[03:40]** E aqui, ó, subiu a interface gráfica dele. E aí a gente põe aqui de novo o pass. Vocês podem ver aqui que é a mesma que eu defini lá. Aqui ele tá, ó, no que eu comentei com vocês. Tá nas metodologias aqui de... no método de entrada dele de autenticação, tem vários, então ele consegue logar com GitHub, com o token JWT, JWT, LDAP, OIDC, Okta, Radius ou o token que é o caso que a gente vai usar aqui, que é a autenticação mais simples, não recomendada pra gente usar em ambiente produtivo e tem aqui os user password também, mas a gente vai usar o token aqui a nível de laboratório.

**[04:26]** Beleza, vamos fazer sign-in. Estamos aqui, essa é a carinha da interface gráfica dele. Aqui vocês podem ver de cara, à esquerda, que tem as secret engines, como a gente falou lá, que são plugins internos do Vault. Então são as metodologias de proteção dos segredos, os motores de geração de segredos. Aqui a gente tem algumas outras funções, então Authentication Method, dá pra habilitar múltiplo fator aqui, dá pra colocar o OpenID Connect Provider, dá pra gente criar grupo, dá pra gente criar algumas entidades aqui. Vamos voltar. Ah, tem uma coisa interessante.

**[05:15]** que vale a gente mencionar. O Vault tem duas coisas aqui, ele tem dois modos de operação também. Ele tem o modo Seal e o Unseal. No momento que eu estou aqui, ele está no modo Unseal, ele está não selado, eu não sei a tradução direta aqui para o... Para o português. Mas ele está destravado. Digamos assim. E o modo seal. Então se eu apertar aqui. Eu vou selar o cofre. Uma vez selado, ele não tem acesso direto às credenciais. Ele fica protegido. Ele está no modo protegido. Digamos assim. Então a gente não vai conseguir dar comando nele. Nem nada. Então o modo selado dele é o modo protegido. Então ele tem esses dois métodos de operação do cofre em si. Vamos voltar para a seal line dele. Então aqui.

**[06:01]** Deixa eu mostrar pra vocês. Aqui eu tenho uma Secret Engine. Vocês podem ver que não tem nenhum segredo guardado aqui ainda. A gente poderia criar um segredo aqui na interface gráfica. Depois a gente faz aqui. Mas vamos criar lá pela CLI. Então aqui na CLI a gente pode fazer alguns comandos aqui pra garantir. Então a gente tem aqui Vault Version. Então a gente pode ver a versão do Vault que está rodando aqui. Então, voltando aqui. Vamos fazer o seguinte, vamos fazer um comando aqui, ó, vault kv, Esse aqui é o módulo lá da Secret Engine, tá? É um Key Vault.

**[06:48]** Put secret barra, Então lá dentro daquele Secret Engine tá criado, que a gente viu lá pela interface gráfica, Eu vou criar uma senha nova lá dentro, eu vou criar uma credencial nova lá dentro, E eu tô chamando de Minha App, tá? Minha, traço, App. API underline key então fosse um exemplo aqui de uma API key igual a nova underline senha então Esse é o comando, opa, ficou aqui errado no começo, nova senha então, pronto. Então aqui ele tá falando que criou a credencial, né?

**[07:42]** Vamos ver aqui na interface gráfica pra gente ver o que aconteceu, então A gente tem que logar de novo, pass Signing. Vamos aqui em Secret Engine, Secret. E aí aqui a gente tem a credencial nova criada, o Minha App. E aí aqui dentro do Minha App, vocês vão ver que tem aqui uma versão do segredo, né? Então a gente tem um Secret aqui dentro. E aí a gente consegue ver a nova senha. Aqui no caso, ele acabou criando com as aspas, Acho que é por causa do meu teclado, tá? Mas se vocês colocarem entre aspas duplas aqui, Ele vai criar só a senha mesmo que tá entre as aspas. Vamos até mostrar aqui, fazer um exemplo. Voltar para o terminal. Vamos voltar para o terminal e atualizar essa senha. Basicamente, o comando é o mesmo.

**[08:40]** Vamos tirar aqui as aspas, vamos ver se vai dar certo. O meu teclado está com aquele layout diferente, Talvez seja esse o problema. Vamos colocar aqui, senha 2. Pronto. Vamos lá agora na interface gráfica. Vamos ver aqui. Então ele já criou uma versão nova dessa credencial. Então vocês podem ver que já mudou o número aqui. A gente vai aqui no segredo. E aqui no segredo já mudou para o senha 2. Então vocês podem ver que até o versionamento da senha funciona de um jeito bem interessante. Aqui a gente consegue ver o path. Para a gente conseguir conectar e pegar essa senha, Então o mount do Secret ou Minha App.

**[09:27]** E via API diretamente, se a gente estiver se conectando no cofre via API, A gente daria um v1, barra secret, barra data, barra Minha App. E aí a gente conseguiria conectar, Usando o token correto, conectar pegando essa credencial. Vamos aqui para o overview de novo. Aqui também tem uma... um pouco de metadados, A gente consegue ver quando foi criado, o último update, A gente não tem máximo de versões, tem aqui o delete, Não tem nenhuma regra de deleção, então Só para a gente garantir, então, lá do lado da CLI, Então Se a gente vir aqui e trouxer aqui o Vault KV, Que é lá o Key Vault que a gente está criando.

**[10:32]** Get minha, opa, secret, barra, Minha, traço, app, A gente vai pegar e vai ver aqui a senha atual. Então aqui embaixo, vocês podem ver a API key, senha 2. Então ele traz, a gente viu aqui que a gente criou e a gente atualizou aqui, tá? E ele mostra aqui as versões, né? Tipo, Se ela foi destruída ou não. Então tem aqui o creation. Então bem simples pra mostrar pra vocês só a operação básica do vault, Tá? Então a gente conseguiu aqui, subimos o vault. De forma bem simples, em modo desenvolvedor. Ele está em modo unsealed, Ou não selado, porque a gente fez login com a senha root. E aqui a gente conseguiu subir e a gente criou uma credencial aqui dentro.

**[11:21]** Então vimos tanto pela CLI quanto pela interface de usuário. Esse é o Lab1. Bem simples. O próximo vai ficar mais interessante. Isso aqui é só pra gente se ambientar com o vault. Vocês percebem que eu subi ele aqui em modo HTTP. Ele não tá em modo seguro. Eu fiz aqui só pra poder simplificar o lab, Tá? Mas ele consegue. E o recomendado é subir em HTTPS com o certificado e tal. Então a gente vai fazer algum lab depois mostrando isso também. Mas aqui é só pra gente começar a colocar o pé Aqui no vault pra gente começar a brincar com ele.

---

← [Conhecendo o HashiCorp Vault](../m04-gestao-de-credenciais-e-segredos/f429-m04-a04-conhecendo-o-hashicorp-vault.md) · [Lab: SSH com One-Time Password](../m04-gestao-de-credenciais-e-segredos/f429-m04-a06-lab-ssh-com-one-time-password.md) →
