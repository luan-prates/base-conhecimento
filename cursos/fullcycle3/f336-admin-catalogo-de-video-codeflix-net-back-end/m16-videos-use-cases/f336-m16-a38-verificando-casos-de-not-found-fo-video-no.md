---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 38
titulo: "Verificando casos de not found fo Video no UploadMedias"
duracao: "03:33"
status: transcrita
conteudo_id: 9975
video_id: "a666e945-a96d-4d42-9fbc-c6578ae249c5"
temas: []
---

# Verificando casos de not found fo Video no UploadMedias

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Refactoring do teste do caso feliz do UploadMedias](../m16-videos-use-cases/f336-m16-a37-refactoring-do-teste-do-caso-feliz-do-uploadmedias.md) · [Implementando a limpeza do storage em caso de erro](../m16-videos-use-cases/f336-m16-a39-implementando-a-limpeza-do-storage-em-caso-de-erro.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos, muito bem-vindos a mais uma aula. E bom, nessa aula aqui a gente vai dar prosseguimento então, e a gente vai criar o teste pra quando ele dá exception, né? Quando ele não encontrar o vídeo, tem que chegar uma exception aqui pra gente. Então, eu vou copiar esse cara, vou duplicar, e vou colocar aqui, né? Chose when video not found. Então, aqui, esse cara, como o vídeo não será nem encontrado, eu não vou precisar desses carinhas aqui, dos filenames. O repository, get, vou precisar disso, não vou precisar mocar com o meu mock, fazer esse mock aqui desse cara.

**[00:46]** Ok, o render eu vou precisar e não vou precisar de mais nenhum desses caras aqui. Na verdade, é, não vou precisar de nenhum desses caras. Ok. Então, bom, o meu repositório mock, quando ele for chamado, eu vou dar um chose async. Chose async. Esse chose async vai ser um new, tem aquele not found exception, que a gente criou. Vamos só ver aqui se ele puxa na application. Not found exception, e a gente recebe a mensagem, né? Então, a gente vai passar aqui. Na verdade, aqui, qualquer mensagem que a gente colocar, vai ser a que vai chegar. Mas vamos por aqui então, vídeo not found. Ok?

**[01:35]** E bom, perfeito, e aí, esse cara aqui vai virar uma action, var action vai ser igual a, vou chamar esse cara aqui. Então, aqui, a gente só precisa verificar se a action vai soltar um exception. Então, vou dar o await aqui, né? Action, chose async. E aí, aqui, eu falo o tipo de exception, vai ser uma not found exception. Not found exception, e eu coloco a mensagem, né? If message, e aqui eu passo a nossa mensagem ali, que é a mesma que veio aqui. Perfeito, e em tese, esse cara já vai até rodar, não precisa nem da gente fazer nada.

**[02:27]** Vamos lá. Cadê? Esse aqui, apelou de mídia, tem dois testes, né? E vamos rodar os dois. Perfeito, rodou. Ou seja, ele já jogou o exception e já caiu aqui fora, que é o que era esperado, né? Já que a gente não tem nenhum outro atrativo ali. Mas por que esse teste é interessante, né? Ah, já era esperado, não precisava nem fazer o teste. Não, o teste a gente está pensando no futuro. Por isso, no futuro, alguém que tenha um atrativo de erro, a gente quer que, com certeza, essa exception não é not found, continue chegando aqui e chegue certinho, exatamente a exception que foi gerada lá no nosso repository. Beleza? Bom, em contraponto com a nossa aula anterior, que teve vinte e poucos minutos, essa aula aqui foi bem mais rápida.

**[03:15]** Então, bom, era isso nessa aula, né? Fazer o nosso teste e implementação. Mas no caso, a gente precisa da implementação do throw, quando realmente o vídeo não for encontrado. Então, na próxima aula, a gente parte para fazer um pouquinho mais de implementação desse cara para fechar ele, beleza? Obrigado pela presença e até a próxima aula. Abraços.

---

← [Refactoring do teste do caso feliz do UploadMedias](../m16-videos-use-cases/f336-m16-a37-refactoring-do-teste-do-caso-feliz-do-uploadmedias.md) · [Implementando a limpeza do storage em caso de erro](../m16-videos-use-cases/f336-m16-a39-implementando-a-limpeza-do-storage-em-caso-de-erro.md) →
