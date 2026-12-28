---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Ambiente"
aula: 1
titulo: "Criar imagem docker php fpm 8"
duracao: "11:49"
status: transcrita
conteudo_id: 12758
video_id: "8cf5250b-7944-4445-ac49-bbb75683d3ff"
temas: []
---

# Criar imagem docker php fpm 8

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Ambiente](f340-m03-ambiente.md)

← [Código-Fonte](../m02-codigo-fonte/f340-m02-a01-codigo-fonte.md) · [Configurar o nginx com php fpm](../m03-ambiente/f340-m03-a02-configurar-o-nginx-com-php-fpm.md) →

## Transcrição

**[00:00]** Então, o que a gente vai fazer agora neste módulo, neste curso? Nós vamos preparar nosso ambiente. A gente vai começar nosso ambiente, primeiramente, com PHP, sem nenhum framework. Vamos começar a trabalhar aqui nas questões conceituais. Explorando bastante as questões de Clean Code, Clean Attacher, Domain Design, etc. A gente vai explorar bastante isso neste capítulo também, neste módulo também. E, vamos lá. Então, eu tenho o meu VS Code aqui, para quem está no Windows, eu super, super recomendo que você trabalhe com o WSL2, acho super importante. Então, aqui no meu VS Code, eu vou abrir aqui em algum local, vou este projeto aqui, ou também poderia vir pelo meu próprio terminal, fica até mais fácil.

**[00:53]** E abre o VS Code a partir dele. Vamos ver aqui, para dentro de quanto faz, de onde você vai trabalhar. Projects, aqui dentro tem o Full Cycle, aqui eu vou criar um novo diretório para este projeto. Um diretório de Full Cycle 3, subscription, Microsoft Subscription. Abre isso aqui com o VS Code.

**[01:45]** Fecha esse outro aqui. E, beleza. Então, agora a gente pode começar a trabalhar aqui. Então, a primeira coisa que eu vou fazer, como a gente trabalha bastante com Docker, eu vou criar aqui um Dockerfile, para começar a partir dele. Temos o Dockerfile. No nosso Dockerfile, o que a gente vai fazer? Primeira coisa, eu defino a versão. Ou seja, o que eu vou utilizar? Qual imagem? Eu vou utilizar a imagem do PHP. A versão vai ser a 8.1.1 FPM. Poderia utilizar uma imagem de Alpine, mas como a gente está simplesmente começando, tanto faz a versão que eu vou utilizar aqui.

**[02:30]** Vou utilizar uma Alpine ou não, enfim. Poderia utilizar uma versão mais recente, como por exemplo 8.3, que já tem umas features bem interessantes. Mas eu vou utilizar essa aqui, porque ela está dentro da minha zona de conforto. Vou definir aqui um arquivo. Chamar de User. Tendo o nome do usuário, para a gente não trabalhar com usuário útil. Eu chamo esse arquivo de FullCycle. User. FullCycle. Beleza. Outra informação que eu preciso passar aqui também. É um UID. Vou deixar com o valor de 1000. É para definir as permissões, o UID dos diretórios. Vou copiar aqui.

**[03:17]** Eu acho bem interessante. Se você quiser fazer isso aqui só para entender a dinâmica, mas se você quiser depois simplesmente copiar qualquer falha, é até melhor para evitar erros. No front. Vou pegar lá do nosso Composer. Vou incluir nessa imagem aqui um Composer na versão latest. Maravilha. Vou copiar isso. Vou copiar isso para o sr. Barra. Composer. Repito aqui para copiar esse diretório. Feito. Vou copiar daqui para cá. Próximo passo. Eu vou mudar as permissões dos meus arquivos diretórios.

**[04:03]** Vou fazer um run. Roda um comando. User. Vou adicionar esse meu usuário aqui. Ao www.data. Vou adicionar ele ao grupo do root. Menos o. Faço aqui meu UID. Menos D. E aqui é o passo home que a gente vai trabalhar. Ou seja, o diretório que a gente vai trabalhar. Home. Barra. UID do usuário. No caso, o usuário. Nosso user. Beleza. O próximo passo agora. A gente roda um run. mkdir para criar esse diretório. Menos P para criar todos os arquivos e diretórios na sequência.

**[04:50]** Para criar todos os diretórios, se eu mandar simplesmente mkdir e tentar criar um folder dentro de outro folder que não existe, eu não crio o diretório anterior. Então, mkdir menos P faz isso. Home. User. Aqui eu coloco .composer. A linha de baixo. Continuo aqui o nosso comando. Agora eu mudo as permissões. phal. Menos R para mudar recursivamente. Eu pego o user. Vamos mudar o usuário e o grupo dos arquivos. Para o nome do nosso usuário. No diretório. Barra. Home. Barra. User. Exemplo. Diretório.

**[05:35]** Barra. Home. Barra. User. FullCycle. Eu poderia instalar uma boa extensão aqui do Xdebug. Por ora não faz nenhum sentido. O que a gente já pode fazer aqui? Onde vai ser o nosso worker de? Basicamente dentro de barra var. www. Perfeito? Define aqui meu user. Ou seja, isso aqui é só para exportar um user. Para não usar o usuário default. Cria root. E é isso. Uma imagem bem simples. Então veja, um Dockerfile extremamente simples. E eu acho que ele vai atender bem. Então agora vamos validar aqui se ficou ok. Então veja, a gente criou nosso Dockerfile. Eu já poderia fazer o build dele. Aí já algo aqui vai trabalhar. Eu vou aqui no nosso documento root. Que vai ficar dentro de public. E um arquivo chamado index.php.

**[06:23]** Então aqui eu vou simplesmente. Por hora fazer aqui um phpinfo. Para a gente ter algum debug. E é isso. Vou adicionar aqui um editor.config. Para não ter essa extensão. Bom que eu já instalo aqui também. Chamada editor.config. Essa aqui. Editor.config. Extensãozinha. Ela é muito boa. Porque ela cria essa configuração do editor para a gente. Aqui na raiz. Generate editor.config. Já gera para a gente aqui. Agora eu simplesmente customizo ele. Beleza? Aqui eu defino. E mostro o tab e vale um espaço. E cada espaço. Cada tab vale quatro espaços.

**[07:09]** É exatamente isso que eu preciso. E aqui eu falo para adicionar uma linha. Adicionar uma linha no final do arquivo. Passar true. Perfeito. Vamos já dar uma padronizada aqui no nosso código. Os arquivos etc. Com o docker file criado. Eu já vou criar aqui também. Um docker compose. Docker compose. A yaml. Ou yaml. Beleza? Então aqui eu defino primeiramente a versão. Então eu vou utilizar aqui a versão 3. Você pode utilizar a versão de acordo com a end do seu docker. Vamos definir nossos serviços. Meu primeiro serviço que também ajuda a completar. Porque eu tenho as extensões aqui. O docker. Extensões ajudam bastante. E também quando a gente cria esse arquivo aqui.

**[07:54]** Ele já sugere as extensões também. Vou filtrar aqui por docker. Todas elas ajudam bastante. Então meu primeiro serviço vai ser o nosso app. O app. Eu vou construir ele. Não vou pegar uma imagem para ele. Vou construir a parte desse docker file. Então para isso. Eu passo aqui o meu contexto. Qual que é o meu contexto. Ponto barra. Ou seja, eles estão no mesmo diretório aqui. Se eu tivesse dentro de um diretório chamado docker php. Aí eu passaria aqui o pfd. Aqui eu falo o nome do meu docker file. Nem precisa passar. Porque o nome do docker file é docker file. Mas se fosse um docker file.prod. Docker file.local. Aí eu preciso pescar. Assim é só colocar mais declarativo. Aí tanto faz também.

**[08:40]** Define qual que é o nosso workerdir. Esse carinha aqui. Worker. Se eu não coloco errado. Working. Dir. Qual que é o workingdir aqui. Ou barra, var, www. Que é exatamente o mesmo que a gente definiu com o nosso docker file. Para verificar nossos arquivos. Beleza. Aqui, workingdir. Feito. Mesmo. Volumes. Esse volumes aqui é só para mapear os arquivos atual. Para dentro de barra, var, www. Ele consegue sincronizar os arquivos dentro do nosso projeto. Que é para dentro do container. Beleza. Eu vou definir também o nosso network.

**[09:27]** Aqui são as redes que a gente já conectava. Vou chamar de app.php. Tanto faz o nome da rede aqui. E para finalizar a gente declara essa rede. Então, networks. Enquanto tem apenas esse container. Aqui a gente tem nosso app.php. Aqui eu poderia falar que é uma rede externa. Que eu decreia ela antes. Eu poderia fazer outras configurações. Nessa rede aqui eu vou simplesmente defini-la com um drive. Do tipo bridge. Beleza. Então por hora é isso. E só para começar a brincadeira aqui. Esse meu terminal aqui. Vou dar um docker. Só para ver se tem algum erro. Compose. App-d. Vai subir todos os serviços para declarar nosso docker compose. Subindo aqui.

**[10:12]** Teoricamente tudo certo. E vamos aguardar ele baixar essa imagem ali. Que é aquela versão certinha. Não sei de onde é. Procedimentalmente demora um pouco mesmo. Pelo menos a primeira vez. Porque eu não tinha essa imagem aqui na minha máquina. Do php. Exatamente com essa versão. Vamos conferir aqui. Deu um erro aqui. Deve acontecer isso. Justamente aqui nesse stage. Onde faz o nosso mkdir. Vamos entender aqui. Por que? O que eu fiz errado? Onde eu comi bola? Por isso que é importante. Ao invés de fazer isso daqui.

**[10:57]** Você simplesmente copiar. Porque aí evita erros. Eu vou copiar isso aqui de um outro. Que eu já tenho aqui. Porque aí evita erros. Replace. Realmente estava tudo certo. Vou precisar dar um update aqui. Antes para conseguir fazer isso. Mas vamos ver. Vamos dar aqui de novo. Olha só. Já deu certo. Foi um pequeno detalhe. Acabei esquecendo. E eu sugeri que você. Simplesmente. Como já entendeu a dinâmica. Como funciona esse cara aqui. Simplesmente copia. Vamos olhar aqui nos containers. Docker. Compose.

**[11:42]** Test. Tem que o nosso container. Rodando certinho. Exatamente o que a gente precisa. É isso aí. E bora continuar.

---

← [Código-Fonte](../m02-codigo-fonte/f340-m02-a01-codigo-fonte.md) · [Configurar o nginx com php fpm](../m03-ambiente/f340-m03-a02-configurar-o-nginx-com-php-fpm.md) →
