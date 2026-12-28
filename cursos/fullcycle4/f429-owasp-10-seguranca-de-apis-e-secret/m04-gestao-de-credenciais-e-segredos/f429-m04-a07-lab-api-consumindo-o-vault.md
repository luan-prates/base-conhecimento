---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "OWASP 10, Segurança de APIs e Secret Management (Vault)"
modulo: "Gestão de Credenciais e Segredos"
aula: 7
titulo: "Lab: API Consumindo o Vault"
duracao: "10:27"
status: transcrita
conteudo_id: 19033
video_id: "89bbaacd-d1da-4cb3-bda7-3f76a9083877"
temas: []
---

# Lab: API Consumindo o Vault

[Full Cycle 4.0](../../00-full-cycle-4.md) › [OWASP 10, Segurança de APIs e Secret Management (Vault)](../f429-owasp-10-seguranca-de-apis-e-secret.md) › [Gestão de Credenciais e Segredos](f429-m04-gestao-de-credenciais-e-segredos.md)

← [Lab: SSH com One-Time Password](../m04-gestao-de-credenciais-e-segredos/f429-m04-a06-lab-ssh-com-one-time-password.md) · [Shift Left e Modelagem de Ameaças](../m05-governanca-e-auditoria/f429-m05-a01-shift-left-e-modelagem-de-ameacas.md) →

## Transcrição

**[00:00]** Então galera, vamos pro nosso Lab 3. Esse Lab é mais interessante, na minha opinião, pelo menos porque a gente vai demonstrar uma conexão direta de uma API, uma APIzinha simples, uma aplicaçãozinha simples, resgatando uma credencial do Vault. Então a ideia é a gente criar uma credencial lá, simples, no Vault, e essa API vai resgatar essa credencial e vai apresentar pra gente aqui em tela, vai apresentar a gente ali no JSON da API. Primeiro passo. Bem simples, a gente vem fazendo toda hora aqui, né? Então a gente vai abrir um terminal. Vamos dar um zoom no terminal. Vamos fazer um vault server -dev -dev -root -token -id. Aqui o processo do Vault estava rodando ainda.

**[01:16]** Então, ele estava ocupando aqui o espaço da porta, então a gente matou ele e subiu de novo. Então, a gente já tem o Vault rodando aqui, ó. Então, vamos fazer aquele processinho de sempre. Vamos copiar isso aqui. Vamos abrir uma nova aba do terminal. Pronto. Vamos exportar essa aba. Vault login root. Então, beleza. O Vault está funcionando. A próxima parte aqui dentro do Vault, a gente vai criar a credencial, vai criar a senha lá dentro. Então, vou trazer aqui o comando, colar, então aqui ó, vault kv, então aqui a gente tá fazendo, usando o secret engine chamado keyVault, uma secret engine chamada keyVault, então vou fazer um método put nela, e aí a gente tá criando o secret e... minha app, tá bom?

**[02:14]** Dentro desse método aqui a gente tá criando um secret minha app. E aí a gente tá definindo a API key como a senha secreta 123, tá? Depois a gente mostra isso aqui lá na interface gráfica como que ficou. Então pronto, ó. A senha tá criada. Vamos dar uma olhada na interface gráfica como que ficou. 7, 0, 0. Não tá aqui não. Então estamos aqui na CLI do cofre. Pra vocês verem, ó. Secret minha app e ele tá falando que tem uma versão aqui ó. Secret e aí a senha secreta um dois três, então foi o que a gente criou lá na CLI também já tá refletindo aqui na interface de usuário, na interface gráfica. Agora a gente só precisa criar uma aplicaçãozinha bem simples para poder usar essa senha aqui, esse segredo, e vamos lá para fazer essa aplicaçãozinha.

**[03:25]** A aplicação está criada aqui. Vocês podem ver que a gente já tem a conexão. Então a gente está fazendo o import do HVAC. Que é a biblioteca que consegue. Que é o client aqui do Vault. Estamos importando o Flask. E o Flask e o JSON Info. Que são coisas aqui do Python. Estamos dando aqui um nome para o Flask. E aqui onde já começa a ficar interessante para a gente. O Vault URL. A gente está criando uma... uma variável aqui chamada Vault URL e ela vai ser o nosso local aqui na porta 8200, o Vault Token vai ser o root, então a gente está fazendo aqui de uma forma bem simples a conexão aqui, isso aqui não é a forma orientada em produção, a gente até coloca em produção use um app role ou outras formas de autenticação, isso aqui é só a nível de teste mesmo.

**[04:17]** Então aqui a gente vai inicializar, vai fazer a conexão com o Vault. vai verificar se está autenticando, se não tiver autenticando ele vai dar um erro aqui lá na API, vai mostrar lá no navegador, se ele conseguir ele vai ler aqui a credencial e jogar no path o minha app, e aí por fim quando a gente der um barra getCredential, o barra getCredential vai trazer pra gente aqui essa... esses campos aqui do JSON, ele vai dar um sucesso, origem hashcorp vault e vai trazer a senha atual lá do momento, tá? E aí a gente faz uma troca de senha aqui pra ver como é que vai ficar. Então aqui na minha tela direita vocês estão vendo o diretório onde está o app .py, que é a aplicaçãozinha que a gente criou aqui.

**[05:03]** Agora vamos abrir um terminal aqui. Vamos criar um ambiente pra gente conseguir rodar isso aqui sem ter nenhum problema aqui com a minha máquina também e tal. Primeira coisa que a gente vai fazer, deixa eu pegar aqui os comandos que estão aqui no paralelo. A gente vai criar um ambiente virtual do Python, tá? Então vamos lá, a gente vai criar aqui. Vamos criar o Python. Então beleza, ele já até criou aqui, já mostrou aqui pra gente que tem um ambiente virtual rodando. Vamos voltar lá.

**[05:55]** Aí a gente vai pular para dentro do ambiente virtual do Python. Então aqui à esquerda vocês conseguem ver o venv. Isso quer dizer que a gente está dentro do ambiente virtual do Python. Agora a gente só precisa instalar uma dependência aqui dentro do ambiente virtual. Então a gente vai fazer um pip install flask hvac. Legal. Então instalamos o hvac. E aí se tudo der certo é só agora a gente rodar o... Vamos dar um. clear aqui se tudo der certo é só a gente rodar o python .app agora então vamos tentar rodar aqui o o app .py python app .py beleza então ele tá rodando agora vamos ver se ele tá rodando mesmo vamos garantir aqui então aqui a gente tá vendo o cofre vamos abrir uma nova aba aqui 127 Vamos trocar. Opa, não é o vault que a gente está querendo.

**[07:13]** Agora a gente vai na porta 5000. Que foi a porta que definimos lá. Que é onde vai rodar a nossa payzinha. Legal. A pay está rodando. Agora é a hora da verdade. Vamos ver se a gente bater aqui no barra credential. Já está aqui também. Se a gente for no barra credential. Se ela está funcionando. Então, legal. Deixa eu dar um zoom aqui. Ctrl mais. Vocês podem ver que aqui ela está trazendo a credencial recuperada. Para vocês verem, vamos colocar aqui do lado. Vamos trazer o terminal. Cadê o terminal do Vault? Aqui Está o terminal do Vault.

**[08:00]** Vamos colocar o terminal do Vault aqui do lado. Deixa o Firefox. E aí a gente vai fazer o seguinte. Vamos mudar essa senha e colocar a senha nova. Senha nova. Pronto. Agora a gente pode ver que tem duas versões aqui da senha. Vamos atualizar aqui, ó. Uma travadinha aqui na minha tela. Mas vamos atualizar aqui. Ah, então trouxe a senha nova aqui. Vamos fazer mais uma vez. Senha nova, underline 2. Pronto. Vou fazer aqui. Então mudou. Então, assim, ó. É um lab bem simples.

**[08:49]** Mas só para vocês verem a forma que a API consegue recuperar o Vault, recuperar a senha lá do Vault. Se a gente tivesse feito um pouquinho mais avançado, como no lab anterior, a gente poderia ter colocado policies aqui, a gente poderia ter colocado uma senha complexa, ter configurado uma senha complexa. Mas a ideia aqui era só demonstrar para vocês mesmo. Uma forma um pouco mais simples de uma API mesmo, de uma aplicação simples, recuperando aqui a senha do Vault. Então, toda vez que a gente vem aqui e seta uma senha nova, segurança em APIs 2026, e a gente vem aqui na API.

**[09:37]** Ela vai trazer a senha nova lá do Vault, tá? Então, a senha já não está mais no código da aplicação. Vocês podem ver isso aqui. O que está lá no código da aplicação é o root ali, no caso, né? O token root. Mas aquilo ali é só um exemplo. A gente poderia ter colocado ali um app role para conexão. A gente poderia ter colocado um método de autenticação via um token connect. A gente poderia ter colocado várias coisas ali, dando só um token para a aplicação para que ela faça a recuperação da... da credencial em si. E aí, dentro aqui desse comportamento, a gente poderia fazer um controle muito maior da credencial, fazer rotação, controlar o versionamento, isso ficaria bem mais interessante. Então, era isso que eu queria mostrar para vocês nesse lab, um lab mais direto também. Espero que tenham gostado. E é isso, pessoal. Obrigado pela atenção e até a próxima.

---

← [Lab: SSH com One-Time Password](../m04-gestao-de-credenciais-e-segredos/f429-m04-a06-lab-ssh-com-one-time-password.md) · [Shift Left e Modelagem de Ameaças](../m05-governanca-e-auditoria/f429-m05-a01-shift-left-e-modelagem-de-ameacas.md) →
