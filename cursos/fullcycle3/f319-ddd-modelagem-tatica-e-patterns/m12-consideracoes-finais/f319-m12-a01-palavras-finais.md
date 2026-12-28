---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Considerações Finais"
aula: 1
titulo: "Palavras finais"
duracao: "05:04"
status: transcrita
conteudo_id: 7823
video_id: "d99fc54b-1cba-40f0-a738-6421f4462033"
temas: []
---

# Palavras finais

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Considerações Finais](f319-m12-consideracoes-finais.md)

← [Fabricando o agregado de Order](../m11-factories/f319-m11-a05-fabricando-o-agregado-de-order.md)

## Transcrição

**[00:00]** Bom pessoal, é o seguinte, a gente está chegando no final aqui desse nosso módulo aqui onde a gente está falando sobre patterns, sobre DDD, legal? Eu espero que você tenha curtido bastante aqui essa nossa jornada, como dá para perceber é bastante coisa, mas eu gostaria muito de te relembrar algumas coisas e dar algumas dicas para você. Lembre-se sempre galera, pense no coração do software, delegue necessidades de implementação para depois. Você pode postergar diversos tipos de decisão, como qual é o banco de dados, qual é o sistema de cache, qual é o cliente de e-mail, você consegue postergar se você vai trabalhar com API, se vai ser comand-line interface, se você vai trabalhar com gRPC, todas essas decisões podem ser postergadas.

**[01:00]** Quando você for começar a desenvolver um software novo, comece pelo domínio, coloque as regras de negócio nessa camada do domínio, evite criar entidades e agregados anêmicos, consiga diferenciar as entidades do seu ORM das entidades dos seus agregados, são coisas completamente diferentes. Utilize fábricas para que você não fique dependente de como um objeto é criado, de como ele foi implementado e o mais importante durante todo esse processo, galera, não, mas em hipótese alguma, troque a ordem na hora de você sair criando as suas aplicações.

**[01:52]** O que a gente vê hoje em dia, muito claramente, é que quando você recebe um projeto para fazer, muita gente já tenta fazer um CRUD e já gera um API funcionando, isso pode até parecer bonito. Nossa, como você é rápido, já tem até Open API com Swagger ali, mas galera, isso aí no final das contas é algo pouco, é algo que não carrega regra de negócio, é algo que não vai agregar necessariamente para o negócio, normalmente softwares, eles nunca vão ser necessariamente um CRUD, sempre tem algo por trás disso, então tente descobrir o que é esse algo, e como que você sabe o que é esse algo?

**[02:44]** Conversa com o Domain Expert, perceba o que muda ali no seu agregado, normalmente as razões de mudanças são as suas regras de negócio, e com isso você vai ter uma vida muito mais feliz, porque o seu software vai estar fundamentado na necessidade do negócio, e ele não vai estar fundamentado em uma API que você criou, API é simplesmente um detalhe, o que importa é o coração do software, o resto é complexidade acidental, é uma complexidade simplesmente de tecnologia que a gente resolveu colocar lá, e é aquela história, quando a gente está falando de Domain Driven Design, a gente está falando em resolver o problema no coração da aplicação, então desenvolver software com Domain Driven Design, ele tem que ser mais fácil do que desenvolver software sem Domain Driven Design, mas o mais fácil que eu estou colocando aqui, não é por conta dos padrões, o mais fácil de desenvolver um software, o que torna um software mais fácil de ser desenvolvido do outro, não é o tipo de tecnologia que você vai utilizar, mas sim o entendimento do negócio e fazer com que o seu software represente uma solução para aquele negócio, então isso que ajuda.

**[04:12]** Agora, obviamente, se você vai fazer o sistema, o site, o botequim da esquina, eventualmente não faz nem sentido você querer trabalhar dessa forma, agora, se você quer trabalhar com aplicações de grande porte, você vai precisar de técnicas mais avançadas para conseguir entender o que está no coração do software, o Domain Driven Design é uma metodologia que já vem se provando ali desde a década de 2000, desde o início de 2000 até hoje, de ser muito eficaz e sendo utilizada ali pelas grandes empresas, pelos grandes desenvolvedores, arquitetos e tudo mais, maravilha? Então, espero que você tenha curtido isso aqui, que você tenha aprendido esses principais padrões e que tudo tenha ficado mais claro para você.

**[04:59]** Maravilha? Um grande abraço, tudo de bom e até mais!

---

← [Fabricando o agregado de Order](../m11-factories/f319-m11-a05-fabricando-o-agregado-de-order.md)
