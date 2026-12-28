---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura Multitenant"
modulo: "Introdução à arquitetura multitenant"
aula: 4
titulo: "Diferença entre multi-tenancy e multi-instance"
duracao: "06:37"
status: transcrita
conteudo_id: 16305
video_id: "bf664945-42a9-4fb3-ae85-717f8f28e4c1"
temas: []
---

# Diferença entre multi-tenancy e multi-instance

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura Multitenant](../f416-arquitetura-multitenant.md) › [Introdução à arquitetura multitenant](f416-m02-introducao-a-arquitetura-multitenant.md)

← [Exemplo do mundo real](../m02-introducao-a-arquitetura-multitenant/f416-m02-a03-exemplo-do-mundo-real.md) · [Vantagens e desvantagens](../m02-introducao-a-arquitetura-multitenant/f416-m02-a05-vantagens-e-desvantagens.md) →

## Transcrição

**[00:00]** Olá pessoal, seja bem-vindo a nossa aula sobre diferença entre multi-tenant e multi-instance. O objetivo dessa aula hoje é deixar esses conceitos um pouco mais claro, ok? Então vamos começar falando sobre multi-instance primeiramente. Cada cliente tem o seu próprio banco de dados, sua própria aplicação e seu próprio deploy. O que isso quer dizer? Se uma empresa tiver um conjunto de clientes, então para cada cliente ela vai ter que ter um conjunto de aplicação, banco de dados e entrega desse software também. Então imagine em casos antigamente, onde uma empresa tinha vários clientes, então cada cliente tinha que ir localmente com um disquete, um CD, um pendrive, e instalar aquele conjunto de aplicação e banco de dados separado por cliente. Então cada cliente tem seu parque, cada cliente tem sua máquina. Já aconteceu o caso também em ter um único servidor e você ter máquinas virtuais ou sistemas operacionais instalados e cada sistema operacional desse também era um cliente, divid também ali seu disco, sua aplicação e seu banco de dados, ok?

**[01:08]** Um exemplo bem claro é 10 clientes, você teria 10 aplicações. No caso do Multitênis, que é o objetivo do nosso curso, seria diferente, ou seja, você ter uma única aplicação e às vezes até o mesmo banco de dados e vários clientes acessando esse recurso. Então, o cliente A acessa na mesma aplicação, o mesmo banco, o cliente B também e o cliente C. E o mais importante é o fato de que, para trabalhar com multi-tenancy, os dados de cada cliente têm que estar isolados. O dado do cliente A não pode ser acessado pelo dado do cliente B. Fiz aqui uma tabela comparativa para a gente entender um pouco desse mundo. Falando sobre o aspecto de custo, no caso da multi-instância é um custo alto, porque você precisa ter infra separada para cada cliente, e isso vai escalando também o custo, e ter pessoas especializadas, como nós já conversamos em outras aulas.

**[02:04]** E no caso do multi-tenancy não. É uma única aplicação e às vezes o mesmo banco de dados. Falando também até a questão do banco, a questão de licença também. Nós temos bancos licenciados ou pagos, em qual a licença são caras. Imagina um cenário de multi-instance e para cada cliente você teria que ter obrigatoriamente uma licença de cada banco. E no caso de multitênis, não. Muitas das vezes você tem um único banco de dados, uma única licença para a corporação, o SAS, e os clientes acessam aquele banco de dados ali. No caso de isolamento, no multi-instâncias ele é feito fisicamente, cada instância, cada conjunto de aplicação barra banco de dados é separado, isolado, e no caso de multi-tenancy isso é feito virtualmente ou logicamente. No caso de escalabilidade de multi-instância, ela é limitada ao cliente, aos recursos que o cliente tem para escalar aquela infraestrutura, e no caso de multi-tenancy é uma escalabilidade alta.

**[03:00]** De acordo com a demanda, ele vai escalando tanto para cima, horizontalmente, ele vai ampliando ou enxugando. E no caso de deploy, o multi-instance, eles são deploy separados, para cada cliente existe um deploy, e no caso de multi-tenancy, não, ele é centralizado, ele é um deploy único, contínuo, onde você chega lá e todos os clientes estão atualizados automaticamente então beleza como que eu posso usar cada modelo desse Ok vamos falar aqui ó aplicações com requisitos regulatórios rígidos bancos e saúdes o modelo mais recomendado seria o de multi Insta se cada banco cada posto de saúde por exemplo deveria ter seu parque ali de servidores e tecnologia para atender suas aplicações tá bom clientes que exigem customizações profundas ou plugins exclusivos né realmente são casos bem atípicos então a recomendação é que trabalha com multi Insta-se SaaS para milhares de pequenos e médios clientes, no caso, como eu citei, a conta azul, né?

**[04:05]** Na aula passada. Então, o mais recomendado é você ter uma multitenância, uma única aplicação. O banco de dados ali depende da forma que a empresa gostar de trabalhar, o cenário, e milhares de pessoas estarem acessando ali aquele recurso, tá? Poco e reduzir custos de infraestrutura. Seria multitenância se tem em uma aplicação em um banco de dados, por exemplo. Também você vai ter redução de custo considerável. Precisa de deploy e manutenções simplificadas. Como nós falamos no slide anterior, no caso do multi-instance o deploy é individualizado enquanto o do multi-tenancy é centralizado. Você atualizou em um único local todos os clientes serão refletidos nessa atualização, serão usufruídos dessa atualização. Clientes que enterprise com demanda específica você pode usar o modelo híbrido, você ter algumas situações multi-instance e algumas situações multi-tenancy ou multi-instance somente. E a dica mais importante, muitas empresas também começam com muito Instance pela simplicidade. Eu tenho aqui minha máquina virtual, eu tenho aqui meu servidor, instala a tua aplicação aqui e em determinado momento ali do tempo, ela vai e migra para a Multitenant de acordo com a escala, né? Não, a minha empresa está pequena, eu vou começar ali testando o seu software, eu vou colocando aqui, no momento que eu entender que vai ser mais barato eu colocar na nuvem, eu vou lá e coloco no modelo de multi-tenant.

**[05:28]** Bom? Vamos ver um resumo rápido do que nós vimos nessa aula. Multi-tenant é mais barato e escalável, mas o isolamento é lógico e, mais importante, exige cuidados. Bom? Nunca um cliente deve acessar os dados de outro. Multi-instance é mais seguro por padrão, claro, o isolamento é físico, o HD por exemplo, não tem como em outro local você acessar um outro HD, mas custa mais e não escala tão bem, sempre vai precisar de alguém especializado, de mais equipamento, mais infraestrutura e mais custo. Saber a diferença entre eles é fundamental para fazer a escolha certa do projeto, que foi essa tabelinha que a gente viu agora no final, tá bom? Então, Dantas, eu quero fazer uma consultoria, fui contratado para fazer uma consultoria.

**[06:14]** Então, você vai lá, avalia a situação do teu cliente e você consegue analisar se para ele vai ser melhor manutenção, o custo a longo prazo, o suporte, tudo, ser um modelo ou multi-instance ou multi-tenancy. Tá bom? Na próxima aula nós vamos falar sobre vantagens e vantagens do modelo de multi-tenancy. Ok? Obrigado e até a próxima aula.

---

← [Exemplo do mundo real](../m02-introducao-a-arquitetura-multitenant/f416-m02-a03-exemplo-do-mundo-real.md) · [Vantagens e desvantagens](../m02-introducao-a-arquitetura-multitenant/f416-m02-a05-vantagens-e-desvantagens.md) →
