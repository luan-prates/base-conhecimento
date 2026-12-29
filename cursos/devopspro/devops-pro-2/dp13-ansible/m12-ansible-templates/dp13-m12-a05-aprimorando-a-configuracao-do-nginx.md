---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Ansible"
modulo: "Ansible Templates"
aula: 5
titulo: "Aprimorando a configuração do NGINX"
duracao: "11:38"
status: transcrita
conteudo_id: 344
video_id: "c3af98c3-bf7f-4e54-994b-44827216aace"
temas: []
---

# Aprimorando a configuração do NGINX

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Ansible](../dp13-ansible.md) › [Ansible Templates](dp13-m12-ansible-templates.md)

← [Template com estrutura de repetição](../m12-ansible-templates/dp13-m12-a04-template-com-estrutura-de-repeticao.md)

## Transcrição

**[00:00]** Então agora vamos fazer o seguinte, vamos mudar o arquivo playbook que eu criei anteriormente com o Nginx e aquela página web. Agora eu quero dinamicamente especificar o nome do usuário, quero especificar também a senha para poder criar o usuário e também mudar o parâmetro no nginx.conf, mudar a especificação do usuário que vai estar sendo executado. Eu vou ter que utilizar o usuário que eu estou querendo trabalhar naquele momento. Eu tenho aqui já o projeto inicial, onde eu tenho aqui o arquivo de inventário, a página HTML, o endnex.conf, todos esses arquivos vão estar aí na plataforma, você pode baixar eles, compactar e acompanhar aqui.

**[00:48]** E eu tenho aqui o inicial que a gente fez até o momento no decorrer das aulas. Criando aqui o usuário, colocando aqui o MKPath, definindo aqui a senha de utilização, que vai ser criptografado aqui em seguida. Eu tenho aqui a criação da senha e aqui eu já tenho algo que eu tenho que mudar. Eu tenho aqui o usuário fixetrizado, porque eu vou trabalhar com o usuário que eu especificar na hora de executar. Certo? Então, aqui eu vou mudar o nginx conf, o playbook e vou criar também o arquivo de variáveis.yaml que vai ser aqui onde eu vou especificar as variáveis. Aqui eu já posso colocar o usuário, que aí eu vou especificar as variáveis. Aqui eu já posso colocar o usuário, né?

**[01:45]** Que aí eu vou botar aqui Fabrício Veronese, inicialmente. E eu vou mudar aqui a senha também. Não vou colocar a senha aqui, não. Pô, Fabrício, mas eu vou botar aqui a senha dessa forma, hardcode e tal, pô, assim exposta. Calma, a gente vai ver como melhorar isso depois a gente vai ver como trabalhar com volta também não é esse bom mais para frente mas assim dessa forma por enquanto tá de boa tá de boa então beleza aqui senha e tal pegando aqui o std out agora que que a gente vai fazer aqui a gente vai parametrizar o usuário então usuário eu vou colocar aqui na usuário é vou tirar aqui criar o usuário daqui Fabrício Veronese que a gente vai criar o usuário e aqui eu vou colocar o nome do usuário lembrando que eu vou trabalhar com template aqui que vai ser baseado no Jinja onde eu pego a variável e coloco aqui entre chaves duplas.

**[02:47]** Defini aqui o BIM Bash, beleza. Aqui, ok. Aqui também está ok. Aqui embaixo, eu tenho que mudar também o group e o owner da chave SSH. Vai ser aqui também o usuário. Deixa eu copiar aqui, que vai ficar mais fácil, certo? Vou botar aqui, vou botar aqui também, certo? E criar aqui o diretório SSH lá remotamente, aqui eu vou ter que mudar também, ter que colocar aqui o usuário, né, porque eu vou criar a pasta SSH lá remotamente no servidor. Aqui tem que estar entre chaves. Então, o que eu fiz aqui? Eu parametrizei a criação do usuário, o diretório que ele vai criar lá do SSH, para poder depois copiar a chave SSH para as minhas máquinas remotas.

**[03:46]** Aqui eu vou até fazer o seguinte, eu vou parametrizar esse carinha também. Vou pegar esse carinha aqui e vou botar aqui, ó, chave pública. Vou botar aqui, né, e o padrão não vai ser terraforma, a gente no caso está utilizando aqui a chave aula. Aqui no caso eu vou pegar aqui o nome da variável, vou colocar aqui também, certo? Dessa forma. E aqui, no caso, eu tenho que mudar o autorizeedquiz, porque eu vou copiar o autorizeedquiz com a chave pública que eu estou trabalhando. Nesse diretório aqui que eu acabei de criar. Então, aqui eu vou colar aqui, certo? Dessa forma. Aqui entre aspas, se não dá cagadinha, porque eu estou trabalhando aqui com variáveis, estou trabalhando com templates.

**[04:41]** Aqui, beleza. A gente já parametrizou aqui tudo que tinha que parametrizar, agora vamos aqui para baixo instalar o Nginx e executar a página web, o remote user vai ser no caso aqui o usuário Fabrício, que é o que eu estou utilizando aqui, vão ser todos os hosts, vou copiar a página web que vai ser utilizada, no caso vou utilizar aqui a index, eu vou fazer aqui uma setinha de copiar o path, para poder pegar aqui o caminho completo. Poderia colocar esse... Ah, não, já está aqui, já está aqui como o corrente, o que eu tenho que mudar é aqui, o Fabrício Veronese index.html no caso, eu vou novamente mudar para cá e vou colocar entre aspas é porque eu tô trabalhando com template aqui tá tudo certo tô pegando poderia pegar aqui o caminho completo poderia colocar aqui esse cara vai ser fixo né esse carinha vai ser fixo poderia parametrizar mas não vou fazer aqui no caso deixa assim aqui botei aqui a cópia para o usuário o index.html beleza aqui eu vou instalar o enginex certo e aqui eu vou enviar o arquivo com a configuração. Esse ponto aqui eu vou ter que alterar porque eu não vou mais simplesmente pegar aqui e copiar esse arquivo em dinex.conf.

**[06:13]** Por quê? Porque eu tenho que mudar aqui o meu user. O meu user aqui agora não é mais esse, vai ser aqui o usuário. Então agora eu vou mudar esse carinha, não vai ser copy, eu vou utilizar o template, lembrando que eu tenho ele aqui na documentação, vou colocar o link aí embaixo na plataforma, o template module e aqui eu vou seguir o mesmo exemplo, a estrutura inclusive é parecida o copy é bem parecido, só que só muda que eu vou trabalhar com o template. E aqui eu vou mudar o template para nginx.conf.j2, né? Vou trabalhar aqui com o template do Jinja.

**[06:59]** E aqui o destino vai ser realmente o nginx Conf e vai reiniciar aqui o serviço. Certo? Tem um ponto aqui que eu já mudei. Então, é esse ponto aqui que eu pensei que não tinha alterado. Mas tem um outro detalhe. Eu botei aqui para trabalhar com um template. Só que eu não criei aqui o meu template. Eu estou com ele aqui fixo. Então, eu vou vir aqui. Vou renomear esse cara para o nginx.conf.j2 e aqui eu vou definir o usuário. Eu vou trabalhar aqui com o meu usuário e aqui vai ser também o usuário. Dessa forma aqui. Então, agora, tem que mudar aqui também, colocar aqui o usuário também.

**[07:49]** Então, agora, eu estou suportando não só a criação do usuário, a criação de usuário aqui novo, parametrizado, utilizando variável, como também estou suportando aqui a configuração do Nginx utilizando o template. Então agora eu pego esse carinha, vamos ver o que vai acontecer. Vamos executar aqui o Ansible, traço playbook e colocando aqui o extra vars e definindo aqui como o meu variáveis.emo.

**[08:49]** Certo? Lembrando que esse arquivo aqui de inventário, né, tá com as máquinas que eu tenho criada na DigitalOcean. Deixa eu pegar aqui a DigitalOcean e mostrar aqui pra vocês. Tá aqui, ó. Opa. Tá aqui, ó. Eu tenho as três máquinas, então eu vou aplicar essa configuração nas minhas três máquinas. Certo? Vamos lá. Deixa eu fechar aqui. E agora eu executo esse cara. Vem aqui. Opa. Vamos lá. Vamos ver o que vai acontecer. Deixa eu ver o que aconteceu. Opa. Executei errado aqui. Tem alguma coisa que eu executei errada. Ah. Foi engraçado. Não botou aqui não tem problema agora eu executo, vamos ver o que vai acontecer ele vai criar o usuário vai pegar aqui o getInfax, o play de criação de usuário certo, e depois ele vai executar o outro play que é de instalação do Nginx e execução da página web vamos ver o que vai acontecer aqui ó vamos ver o que aconteceu aqui ó verifiquei aqui a senha mantive aqui aquela task aí tá instalando o endnex agora a lá ele foi reiniciou aqui de boa fez aqui a aplicação aplicou reiniciou aqui o serviço do endnex funcionou então agora deixa eu ver aqui né vamos ver aqui colar aqui e tem que estar com a página funcionando.

**[10:27]** Está executando lá com o usuário. De boaça aqui. Se eu colocar aqui o meu outro arquivo. Ou melhor, o meu outro IP. Está mostrando aqui. E deixa eu pegar aqui o outro. Vai estar funcionando também. Então, olha como a gente já evoluiu o projeto, conseguiu parametrizar não só o playbook, mas também os arquivos de configuração. O arquivo de configuração aqui, utilizando o template. Então, a gente deu mais um passo para parametrizar, para fazer um playbook profissional, um playbook que faz você se diferenciar como um especialista que sabe criar soluções baseadas em DevOps. Não simplesmente pega lá e sai copiando e colando transformando o seu playbook em algo extremamente engessado.

**[11:23]** Você tem aqui extrema flexibilidade para reaproveitar esse playbook, distribuir para a sua equipe e conseguir trabalhar de uma forma muito mais reaproveitável.

---

← [Template com estrutura de repetição](../m12-ansible-templates/dp13-m12-a04-template-com-estrutura-de-repeticao.md)
