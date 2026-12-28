---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Terraform"
modulo: "Introdução"
aula: 3
titulo: "idempotência"
duracao: "06:01"
status: transcrita
conteudo_id: 7287
video_id: "d56941df-a142-4001-a5e0-9dce28996392"
temas: []
---

# idempotência

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Terraform](../f311-terraform.md) › [Introdução](f311-m01-introducao.md)

← [Sobre o Terraform](../m01-introducao/f311-m01-a02-sobre-o-terraform.md) · [Terraform vs Ansible](../m01-introducao/f311-m01-a04-terraform-vs-ansible.md) →

## Transcrição

**[00:00]** Bom pessoal, seguinte, nesse vídeo a gente vai falar especificamente sobre algo muito importante e que são conceitos que o terraforme ele leva de forma muito, mas muito forte, que é o conceito de indepotência. E é muito louco porque essa palavra é uma palavra que é um pouco diferente, não sei se você já ouviu falar ou não, mas o grande ponto é o seguinte. Vamos imaginar, por exemplo, que eu entre no meu escritório e acenda a luz. Então eu apertei o switch, como que fala, o interruptor, para a luz estar ligada. Aí se novamente eu entrar no meu escritório e tentar ligar a luz, você vai perceber que o meu switch, o meu interruptor, ele já vai estar apertado, então não tem como eu apertar novamente.

**[00:59]** Então, quando a gente está falando de indepotência, é a forma que a gente encontra para que nós não realizemos uma mesma tarefa mais do que uma vez, é para que a gente não faça coisas de forma duplicada. E o mais interessante disso é que esse é um conceito tão importante quando a gente está trabalhando com terraforme, que vai começar a fazer mais sentido para você. Olha só que interessante, vamos imaginar que eu queira subir um servidor na Amazon, então o que eu vou fazer, eu vou rodar ali o terraforme, ele vai subir o meu servidor na Amazon. Agora imagina que eu quero fazer a alteração de um detalhe no meu servidor, ou subir, vamos dizer, uma VPC, uma VPN, não interessa, e eu vou rodar de novo esse manifesto.

**[01:50]** Então o que acontece aí nesse caso? Já pensou se quando eu rodo esse manifesto, ele cria um novo servidor? E daí se eu rodo de novo, ele cria um novo servidor? Então já dá para perceber que isso não rola, eu quero apenas um servidor, mas eventualmente eu preciso fazer alterações, e quando eu rodar tudo isso novamente, eu não quero que ele crie de novo. Então o terraforme, por padrão, ele tem que ter conceito muito forte de indepotência. O que a indepotência faz? Ela garante que ele não vai executar ou criar esse recurso mais do que uma vez. Ou se houve alguma alteração nesse recurso, que ele possa tentar alterar apenas aquilo. Então isso aí é algo extremamente importante e é um ponto pacífico que o terraforme tem que fazer, porque se isso não funcionar, as coisas acabam ficando um pouco mais difíceis.

**[02:46]** E em paralelo a isso, e que está totalmente ligado, a gente tem um conceito de trabalhar de forma imperativa ou de modo declarativo, e eu quero falar para você essa diferença agora aqui, para que fique mais claro, para te mostrar o que o terraforme faz. Vamos imaginar que eu estou desenvolvendo um programa, bem naquela época de programação estruturada. Então eu falo o seguinte, faça isso, depois faça isso, e depois faça isso. Então ele vai realizar essas tarefas. Se eu executar esse programa novamente, o que ele vai fazer? Ele vai fazer o seguinte, faça tarefa 1, faça tarefa 2, faça tarefa 3. Então ele vai realizar novamente essas mesmas tarefas. E eu não quero isso.

**[03:32]** O que eu quero é o resultado final. Como assim, Weizmann, o que é o resultado final nesse caso? Então vamos imaginar que o meu resultado é ter uma VPC, com toda a subnet, com tudo desconfigurado, e uma máquina ali no final. Então eu rodo aquilo e ele me gera aquilo como resultado final. Se eu fizer alguma alteração no meu código, eu estou mostrando novamente para ele o que? O resultado final. Então quando eu trabalho de forma declarativa, eu explicito o que eu quero como resultado final. O programa tem que se organizar para gerar aquele resultado final. Já na forma declarativa, eu não falo o que eu quero como resultado final. Eu falo para ele executar, steps by steps.

**[04:22]** Então quando eu estou falando assim, olha, de forma imperativa, faça isso, isso, aquilo, ele sempre vai refazer esse espaço. No caso de forma declarativa, não. Eu falo, eu quero isso como resultado final, aí ele vai comparar o que eu tenho agora e o que eu quero no final. Ele vai montar para mim um plano de ação para realizar isso, e se eu estiver de acordo, aí sim o que ele vai fazer? Ele vai executar esse plano de ação e fazer essas alterações. E se eventualmente eu executar novamente, ele vê que o que eu tenho é exatamente o que eu quero como resultado final, ele não vai fazer absolutamente nada, legal? E é exatamente isso que o Terraform faz de melhor.

**[05:07]** Ele tem esse conceito de indepotência muito forte, mas principalmente no processo de provisionamento de infraestrutura. Existem alguns outros pontos que o Terraform tem, mas ele não consegue garantir tão bem essa indepotência. E é por isso que a gente acaba utilizando, eventualmente, algumas outras ferramentas para fazer processos de instalação e configuração de servidores, como o Ansible, por exemplo. Então no nosso próximo vídeo eu quero continuar falando um pouco sobre isso, mas tirar principalmente a dúvida que muita gente tem, qual que é a diferença entre o Terraform e uma ferramenta, por exemplo, como o Ansible.

**[05:57]** Então vamos lá, vamos falar um pouquinho melhor sobre isso.

---

← [Sobre o Terraform](../m01-introducao/f311-m01-a02-sobre-o-terraform.md) · [Terraform vs Ansible](../m01-introducao/f311-m01-a04-terraform-vs-ansible.md) →
