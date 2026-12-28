---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Seu Agente de Atendimento 24h"
modulo: "Curso Completo"
aula: 6
titulo: "Conferir, testar e proteger a Duda"
duracao: "04:51"
status: transcrita
conteudo_id: 92063
video_id: "924d9f14-7b63-4365-b714-403399a417f1"
temas: []
---

# Conferir, testar e proteger a Duda

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Seu Agente de Atendimento 24h](../as10-seu-agente-de-atendimento-24h.md) › [Curso Completo](as10-m01-curso-completo.md)

← [A Duda na VPS](../m01-curso-completo/as10-m01-a05-a-duda-na-vps.md)

Material: <https://drive.google.com/file/d/1zTZATywtnYWnRBWTITGxrPShYdcHG9WU/view?usp=sharing>

## Transcrição

**[00:00]** Fala pessoal, então bem vindos aqui a aula número 6. Na aula passada a gente mudou a Duda de casa, agora ela tá na tua VPS, tu tem também um endpoint com a UAHA, que é a API não oficial de WhatsApp, mas subir não é o fim, a gente tem que fazer um check-up nela, se tá tudo certinho na VPS, antes de nós começar a trabalhar com ela. E aí tem o primeiro prompt dessa aula, na qual a gente vai dar um copy e já vamos rodar aqui esse primeiro prompt. E no fim dessa aula a gente já vai encerrar essa parte do módulo desse curso, que ela tá totalmente funcional aí na tua casa com o teu notebook fechado. O que esse prompt vai fazer? Confere como a Duda tá na VPS, tu acessa com ela do IP da VPS, aí aqui tu pode botar o IP, por exemplo, na qual a gente já tem aqui na mão, e mostra os containers rodando e a quanto tempo cada um tem em pé. Confere se a sessão no WhatsApp da UAHA tá working, no caso se tá funcionando aquela sessão que a gente escaneou, que é recode.

**[00:58]** Confere se tanto o domínio do bot, que é a nossa Duda, e o domínio da UAHA correspondem com o HTTPS, que é o nosso certificado do navegador. E aí vamos lá, já temos aqui, está tudo bem, a sessão do WhatsApp está conectada, containers cad, que é do nossos certificados, beleza, a sessão está default, está working, só tem uma linha de requisição, beleza, painel exposto. E o webhook sem proteção. Então, antes de mexer, o que a gente vai fazer? Vamos lá no nosso WhatsApp e vamos mandar um olá pra Duda, aqui ó, olá, olá, o que tu precisa? Perfeito, já nos respondeu, tá funcionando, porém, o que eu preciso fazer, tá? Eu vou rodar esse segundo prompt, que é pra gente testar o webhook da Duda.

**[01:44]** Perfeito, então, o que aquele prompt fazia? Ele testava a segurança, o que aconteceu? Ele aceitou e respondeu, isso é um problema. E aí, a gente tem o terceiro prompt dessa aula, na qual a gente vai mandar a IA proteger a nossa Duda de qualquer possível ataque vindo de fora. E aí, é só tu colocar aqui, que ele já vai fazer toda a parte do encriptar ali e tudo mais, colocar no env e também se certificar que o webhook está usando uma assinatura de fato, que só os dois se comunicam e nenhuma outra comunicação fora é aceita. Com base nisso, a gente espera um pouco aqui, espera aí a trabalhar. E aí, ela me devolveu aqui, feito isso, o webhook agora recusa chamada falsa. E aí, pra provar isso pra vocês, pessoal, olha só, anteriormente eu rodei aquela chamada falsa e ela me respondeu aqui, sendo que eu não mandei nenhuma mensagem. Então, era muito importante a gente fazer isso, pra garantir a segurança da nossa aplicação, que hoje tá no ar.

**[02:38]** E aí, agora, pra finalizar essa aula, pessoal, a gente vai modificar o nosso CloudMD, porque se tu já fez a nossa masterclass de CloudCode, tu já entendeu que o CloudMD é o cérebro por trás do CloudCode. E aí, aqui ó, anota no CloudMD como atualizar a Duda na VPS, o comando SSH com chave, rota, lógica, regras pra anotar. A partir de agora, a memória que vale é a da VPS, nunca sobrescreve o histórico de lá. Na próxima vez, é só pedir, sobe a Duda pra VPS, que você vai atualizar as mudanças feitas localmente para a Duda na nuvem. Porque o que a gente vai fazer agora, pessoal? A partir de agora, toda e qualquer mudança que a gente fizer na Duda localmente, ela primeiro vai ser feita no computador de vocês, testada pelo terminal, e aí depois, validando a mudança, a gente sobe ela pra produção.

**[03:34]** Porque a gente já tem uma estrutura totalmente funcional dela, mas a gente ainda vai evoluir ela ao decorrer dessa trilha e ao decorrer dos projetos que vai vir junto dessa trilha. Então, aqui já modificamos o CloudMD, anotei tudo no CloudMD na raiz do projeto. Daqui pra frente, quando pedir, sobe, eu sigo esse roteiro sem perguntar de novo. Beleza, ela fez tudo e qualquer mudança aqui no projeto. E aí, vamos ver aqui, o meu CloudMD, ele ficou aqui, Duda guia para CloudCode, agente da treinamento da barbearia, esse arquivo diz como atualizar a Duda na VPS, que roda 24 horas. Perfeito, então tem tudo o que a gente precisa da estrutura que a gente tem hoje. Então, é isso pessoal, espero que vocês tenham entendido aqui, que tenham conseguido colocar ela em produção aí na tua VPS.

**[04:22]** Qualquer dúvida, coloca aqui embaixo nos comentários que eu vou, com todo prazer, responder as dúvidas de vocês. Espero que vocês tenham gostado dessa aula e desse curso, que foi um pouco breve, porque justamente era a ideia de colocar ela na VPS, 24 horas, sem depender mais do teu computador. E no próximo curso, a gente vai evoluir as outras questões, aprender sobre RAG e também colocar ela a fazer o Randoff, fora os outros projetos que vão vir. Então, espero que vocês tenham gostado e até lá.

---

← [A Duda na VPS](../m01-curso-completo/as10-m01-a05-a-duda-na-vps.md)
