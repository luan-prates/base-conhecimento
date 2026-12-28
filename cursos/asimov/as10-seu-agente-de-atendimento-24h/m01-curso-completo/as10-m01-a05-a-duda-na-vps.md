---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Seu Agente de Atendimento 24h"
modulo: "Curso Completo"
aula: 5
titulo: "A Duda na VPS"
duracao: "08:16"
status: transcrita
conteudo_id: 92062
video_id: "8e79e0c6-3038-4112-b710-0c60acf47d24"
temas: []
---

# A Duda na VPS

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Seu Agente de Atendimento 24h](../as10-seu-agente-de-atendimento-24h.md) › [Curso Completo](as10-m01-curso-completo.md)

← [Acessando a VPS com SSH](../m01-curso-completo/as10-m01-a04-acessando-a-vps-com-ssh.md) · [Conferir, testar e proteger a Duda](../m01-curso-completo/as10-m01-a06-conferir-testar-e-proteger-a-duda.md) →

Material: <https://drive.google.com/file/d/1zTZATywtnYWnRBWTITGxrPShYdcHG9WU/view?usp=sharing>

## Transcrição

**[00:00]** Fala pessoal, seja muito bem-vindos então à aula 5 aqui do curso do Agente 24 Horas. E até aqui tu já conseguiu compreender como funciona a VPS, também tu já contratou a tua, eu acredito, e aprendeu a entrar nela com segurança. Tu tá usando a tua chave de segurança SSH e ela tá vazia, somente com o sistema operacional rodando nela. Mas a Duda, como tu pode ver, ela continua aqui no nosso computador. Por enquanto ela tá desativada, estamos retomando a aula aqui. E do mesmo jeito do curso 1, como a gente terminou aqui, ela continua. E no fim da aula, tu vai poder desligar o teu notebook e ela vai responder do mesmo jeito, porque ela vai estar rodando na tua VPS. Então, abre o projeto da onde a gente parou e vem comigo. Antes de ir ali para o Cloud Code, a gente vai olhar uma questão pessoal, a parte do DNS.

**[00:48]** Porque se eu abrir aqui, o que a gente tem que se atentar? A gente tem aqui a nossa VPS, aí eu vou vir aqui. Esse aqui é o IPv4 dela, que é o endereço dela na web. Lembra que a gente ganhou um domínio? A gente precisa apontar algumas coisas ali para o domínio. Então, eu vou fazer o seguinte, vou vir aqui nos domínios. Lembra o domínio que a gente comprou, que a gente ganha em conjunto da VPS? Eu vou vir aqui no DNS e eu vou apontar como eu já apontei. Eu vou verificar se ele tá apontado ou não. Eu vou vir aqui, eu vou botar o bot no nome e o valor. Vou botar o IP da nossa VPS. E o TTL, que é o Time To Live, que é o tempo vivo de cada requisição. Vou botar 300. Aí, o que eu tô fazendo aqui? Eu tô criando um subdomínio para o nosso domínio.

**[01:35]** Hoje, o domínio que eu comprei ali era vitorpaim.tech, mas eu quero utilizar o bot.vitorpaim.tech. Então, eu venho aqui na zona de DNS, coloco aqui do tipo A, que é um subdomínio, coloco o bot, que é o meu subdomínio, e coloco o IP da VPS. E aí, vou adicionar o registro. Feito isso, se você certificou que nas aulas anteriores, você já tinha feito isso e estava tudo certinho, o domínio que você vai utilizar para a Duda já está apontado para a VPS, então, ok, pode ignorar essa parte, só vale conferir para não ter nenhum problema. E aí, agora, a gente volta lá para o nosso Cloud Code. E aí, beleza, voltamos aqui para o Cloud Code. E aí, a gente tem um prompt para utilizar aqui. Vai estar no seu material didático, pode ficar tranquilo.

**[02:22]** E aí, a gente vai ver ele aqui. Quero colocar a Duda para rodar 24 horas na minha VPS da Rocker, que é Ubuntu. O meu domínio já tem subdomínio. E aí, o que eu vou colocar aqui? Eu vou editar, é vitorpaim.tech, e apontado para o IP da VPS. E é por ele que o webhook vai chegar na Duda antes de mexer na VPS, prepara o projeto aqui para subir na VPS o projeto. Então, eu já vou dar um Enter aqui, e vamos aguardar o que ela vai me retornar. E aí, aqui, pessoal, ele já preparou o projeto para subir para a VPS. Só vou olhar aqui, então, projeto preparado e validado localmente, sem subir na VPS, e ainda os três arquivos com git ignore. O que é o git ignore? É o docker ignore, no caso, e o git ignore é para ignorar não subir alguns arquivos. Possuir a imagem, beleza, docker file, cad, de domínio, Duda, perfeito.

**[03:14]** O que a gente vai fazer agora? A gente vai voltar lá na Hostinger, e vamos pegar o nosso acesso. Se eu não me engano, deixa eu ver, acho que eu já tenho aqui o acesso para o VPS1. Eu já tenho ele aqui, mas vamos fazer da maneira mais segura possível, que é a VPS. Vamos na nossa KVM1 aqui, e vamos copiar o root. E vou falar para ele, pode subir, faz o que tem que ser feito. E ele me faz uma pergunta aqui, posso fazer a assinatura do webhook agora, ou prefere subir primeiro, e a gente proteger depois? Vamos subir primeiro, e vamos proteger depois. Sobe primeiro, e protegemos depois. O que é, pessoal? Todo endpoint criado a partir de um domínio, que é o que a gente criou, um bot.vitorpain.tech, a gente tem que proteger com uma assinatura. Ou seja, o bot vai receber essa requisição desse domínio, porém, eu tenho que confiar que essa requisição veio, de fato, do meu bot.

**[04:05]** E aí, é isso que a gente faz, a gente faz a assinatura para validar. Mas aí, sua própria IA vai fazer, a gente não vai precisar botar a mão nenhuma em código, só tem que entender o conceito por trás disso. Então, vamos esperar aqui, e eu retorno quando ela já tiver algum resultado. Então, fica aí. E aí, feito isso, pessoal, então, está aqui. Rodolho me trouxe aqui, a Duda está na VPS, antes de subir, conferir que a VPS estava limpa, VPS nova, sem Docker, nem container, só o SSH, porta 22, e resolvendo de DNS, que era esse monarx-agent, que é da Hostinger. Ela instalou o Docker, copiou o projeto, e aí, eu vou rodar esse segundo prompt, que é preparando e trocando o IP. Então, vou copiar aqui o segundo prompt, e aí, eu boto o IP da minha VPS.

**[04:52]** Então, eu vou puxar aqui, acho que eu tenho aqui, já, ele me trouxe. Se eu não me engano, ele até fez automaticamente isso aqui, pessoal, mas vamos certificar. Feito, a VPS já está pronta, reparei tudo no deploy anterior, realmente. Tem o Docker, tem o domínio também, aponta para cá, beleza, firewall está ativo. Próximo passo seria ler o QR Code pelo terminal, e aí, eu vou mandar esse terceiro prompt e perguntar, isso já foi feito também? Sim, quase tudo já foi feito, dois pontos, foram diferentes do que esse prompt pede, o túnel você ainda não recebeu na porta 3001. O projeto está, o que não foi feito, o env não levei do notebook, montei um novo para a VPS, porque o do notebook tem, tá, entendi. Vamos fazer o seguinte, vamos criar um subdomínio para o AHA.

**[05:38]** Vamos lá na Hostinger, é muito melhor, muito mais fácil. O que a gente vai fazer? A gente vai precisar de um subdomínio para a Hostinger, o bot já está criado. Vamos aqui nos domínio, vamos na vitorpaim.tech, DNS, né, como a gente já tinha feito. Vamos botar o tipo A, e vamos escrever o AHA, e vamos apontar para a VPS. Vamos botar os 300, e vamos adicionar registro. Voltamos para o Cloud Code, fala o seguinte, acabei de apontar um subdomínio, o AHA.vitorpaim.tech. No caso de vocês, vai ser o subdomínio de vocês. Use ele para eu ter uma interface da AHA. E aí, a gente vai encerrar nossa aula por aqui, quando a gente tiver a nossa AHA no ar, basicamente vai ser isso.

**[06:23]** E aí, lembra que a gente, inclusive, no primeiro curso, a gente conectou através de um front, a gente acessou ali o navegador em localhost, é claro, foi local. Então, a gente vai fazer da mesma forma, só que agora a gente vai ter a nossa própria API, não oficial, no nosso subdomínio. E aí, vamos esperar aqui, e eu já volto. E aí, ele me trouxe um código aqui, que a princípio é para eu rodar, vamos ver. Isso, tá, é o código da minha AHA. E aí, vamos vir aqui, e ele me trouxe, temos a nossa AHA, lembra que é o admin, e a senha está aqui, na qual eu vou copiar a senha, fazer login. Vou salvar, muito importante, está com um probleminha aqui, da key. Mesma coisa anteriormente, que a gente estava com esse problema, o worker aqui, eu vou editar o worker, e ele vai pedir aqui a minha API key, que a gente criou lá no curso 1.

**[07:18]** E aí, na qual a gente pode pegar aqui, que é exatamente essa key aqui. Só vou tirar os espaços dela, volto lá no meu painel da AHA, colo, e dou um save, e pronto. Agora, eu tenho ela aqui funcional. E aí, aqui, eu já tenho as seções, o que seria as seções? É o meu celular, que aí eu já vou botar aqui, escanear o QR Code. Estou com o meu celular em mãos, conectar dispositivo, escaneando. Conectado, feito pessoal. Então, é isso, conseguimos conectar aqui, subimos a AHA aqui num subdomínio, como vocês podem ver, está aqui. Está aqui a nossa SISM, que a gente acabou de subir, que a gente estava subindo em localhost. Repara que agora o nosso subdomínio está aqui, muito mais prático. Agora, a gente tem um painel de uma API não oficial de WhatsApp aqui, para poder rodar a nossa Duda.

**[08:08]** E aí, na próxima aula, a gente vai revisar tudo o que a gente fez, e vai aprender aí os conceitos do que foi feito aqui nessa aula, antes de avançar. Então, até lá!

---

← [Acessando a VPS com SSH](../m01-curso-completo/as10-m01-a04-acessando-a-vps-com-ssh.md) · [Conferir, testar e proteger a Duda](../m01-curso-completo/as10-m01-a06-conferir-testar-e-proteger-a-duda.md) →
