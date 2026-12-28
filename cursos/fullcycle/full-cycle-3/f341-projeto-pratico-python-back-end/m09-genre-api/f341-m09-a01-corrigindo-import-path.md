---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Projeto prático - Python ( Back-end )."
modulo: "Genre API"
aula: 1
titulo: "Corrigindo import path"
duracao: "03:41"
status: transcrita
conteudo_id: 12451
video_id: "9193f9cb-a182-46a0-a10f-aa570f63a40d"
temas: []
---

# Corrigindo import path

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Projeto prático - Python ( Back-end ).](../f341-projeto-pratico-python-back-end.md) › [Genre API](f341-m09-genre-api.md)

← [Código-Fonte](../m08-domain-genre/f341-m08-a09-codigo-fonte.md) · [Errata: Import path](../m09-genre-api/f341-m09-a02-errata-import-path.md) →

## Transcrição

**[00:00]** Fala pessoal, tudo bem com vocês? Bem-vindos ao nosso módulo 8 e aqui a gente vai agora implementar a API para o nosso... E aí pessoal, tudo bem com vocês? Bem-vindos ao nosso módulo 8 e agora a gente vai implementar a API para o nosso domínio de gênero, que é o que a gente trabalhou no último módulo, então a gente estava trabalhando aqui na nossa pasta core, que é a pasta que a gente organizou o nosso projeto para a nossa parte de application e entities, e agora a gente vai trabalhar, é claro, no nosso Django Project, beleza? Mas antes disso, tem uma coisa que eu queria ajustar na nossa aplicação, que eu não estava gostando daquela inconsistência, por exemplo, deixa eu ver se eu consigo pegar um exemplo aqui, de modelo, vamos ver, from Django Project, e isso aqui estava me incomodando que a gente estava às vezes importando do Django Project, às vezes importando do SRC, e eu quero mudar para todas as vezes eu ter que importar do SRC, por exemplo, aqui está vendo que eu tenho o SRC core e aqui eu estou direto no Django Project, então nessa aula aqui a gente vai só rapidinho passar pelos arquivos e fazer a alteração para a gente sempre estar utilizando a partir do SRC, que é onde está o nosso código-fonte, e aí sim dividindo para core ou para Django Project, e isso não é obrigatório, mas por exemplo, se você estiver utilizando o PyCharm, o meu pelo menos estava apitando e reclamando, olha, como se Django Project não existisse, porque ele estava esperando algo vindo de SRC.

**[01:33]** Então para fazer isso a gente tem que mudar alguns arquivos, que talvez você lembre de quando a gente configurou o nosso projeto lá atrás, um deles vai ser, claro, o nosso serens.py, a gente vai procurar aqui por Django Project, e vai alterar, olha só aqui, para SRC, inclusive aproveitando que estamos aqui, é uma boa prática que os nossos aplicativos, digamos assim, os nossos próprios, venham aqui no final, então aqui a gente coloca primeiro tudo que é do Django, o third party, de outras pessoas, e aqui a gente coloca o nosso aplicativo. Vamos procurar onde mais tem Django Project, eu sei que tem mais um aqui, por exemplo, tem RLs, e a gente troca para SRC, e aí você vai fazendo isso em todos os lugares que você encontrar esse Django Project, e inclusive você vai ter que fazer no projeto inteiro, então você vai ter que dar um command shift F, e encontra todos os lugares que você está fazendo import de Django Project, e muda para SRC, então eu vou vir aqui, for no SRC, nesse cara aqui também, onde mais, aqui, e nesses testes meus, talvez você tenha outros arquivos, dependendo dos arquivos que você colocou, ou dependendo de onde você está no repositório, mas um dos lugares que a gente sempre acaba esquecendo é o manage.py, tá bom?

**[02:46]** Então a gente não vai mais fazer esse append aqui, no SRC, e vai dizer que a gente está em SRC.djangoproject.sense, tá bom? E tem aquele arquivo de apps também, beleza, deixa eu abrir ele aqui, app.config, eu vou trocar aqui para SRC.djangoproject, tá bom? Então com isso você vai, deixa eu salvar todos os arquivos aqui, eu não sei como salvar tudo no VS Code, mas enfim, o que importa é que você faça a mudança aí no seu lugar, tá bom? Eu vou colocar inclusive aqui o link para o commit do meu código logo depois dessas mudanças, caso você não queira ficar se preocupando em encontrar todos os lugares, você pode só usar de novo esse commit como base, que vai mostrar direitinho os arquivos que eu alterei do último módulo para esse módulo, tá bom?

**[03:31]** Então essa primeira aula foi só configurando aqui para a gente na próxima aula efetivamente criar o nosso app do January, tá bom?

---

← [Código-Fonte](../m08-domain-genre/f341-m08-a09-codigo-fonte.md) · [Errata: Import path](../m09-genre-api/f341-m09-a02-errata-import-path.md) →
