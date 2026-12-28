---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure de video"
aula: 26
titulo: "Corrigindo problemas de refactors"
duracao: "04:12"
status: transcrita
conteudo_id: 9994
video_id: "6de2e92b-45b1-4800-a75f-94c1ce166005"
temas: []
---

# Corrigindo problemas de refactors

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure de video](f330-m24-infrastructure-de-video.md)

← [Testes integrados do método findall do gateway de video pt 2](../m24-infrastructure-de-video/f330-m24-a25-testes-integrados-do-metodo-findall-do-gateway-de.md) · [Implementando o método existsByIds do genregateway](../m24-infrastructure-de-video/f330-m24-a27-implementando-o-metodo-existsbyids-do-genregateway.md) →

## Transcrição

**[00:00]** Olá, seja bem-vindo a mais uma aula. E na aula de hoje a gente vai corrigir os problemas que foram gerados a partir de refactories, como por exemplo a inclusão de um atributo novo na nossa entidade áudio-vídeo-mídia, image-mídia. Esses caras geraram alguns problemas de compilação em outros pacotes, que a gente não voltou pra ver. E agora, pra encerrar esse modulo de infraestrutura de vídeo, quer dizer, a parte 1 da infraestrutura de vídeo, é bom a gente voltar e corrigir tudo. Então, depois, no próximo módulo, a gente vai começar uma segunda parte, que é a implementação do Media Resource Gateway, que é lá que a gente vai fazer a integração com o GCS, para armazenar os vídeos lá na Google Cloud Computing. E, além disso, também vai ter a parte de integração com o Revit, que vai ser a terceira parte do módulo de infraestrutura de vídeo, que vai ter essa integração bem bacana para a nossa aplicação. Então, bora lá. Eu já subi o meu docker aqui, já habilitei o docker, e eu vou simplesmente vir aqui em Tasks, Verification e Test. Eu vou rodar todos os testes do projeto, para ir pegando justamente esses problemas de compilação que a gente já espera. Então, could not resolve with, ok. Então, é with total 1, 2, 3, 4, 5, 6, 1, 2, 3, 4, 5.

**[01:31]** Então, o que que a gente acionou aqui? Ah, tem o checksum. Checksum, claro, mock audio, vídeo. Se a gente acionar aqui um checksum, ok. Vamos continuar executando para pegar o próximo problema de compilação. Audio, vídeo, mídia. Ah, tá. A gente pode usar o próprio checksum aqui também, ok. E, aqui, a gente pode duplicar esse cara simulando aqui um checksum também. E, lá naquele primeiro lá, que eu coloquei só um checksum, a gente pode simplesmente usar esse cara aqui também. Não dá nada.

**[02:17]** Agora, vamos rodar todos os testes de novo. Legal. Opa, bacana. 160 testes já passaram. Agora, começam a vir os testes integrados. É um pouquinho mais lento. Depois, os end-to-end. E, no fim, eu tô tentando ensinar pra vocês a como fazer testes específicos para rodar cada tipo de teste. Depois, a gente vai ter uma aula disso também. Deixa eu aproveitar até e anotar aqui, enquanto os nossos testes estão passando. Tudo passando muito bem. Legal, já estamos nos end-to-end. Opa, já estamos nos end-to-end. Então, tá demorando, mas tá dando bom.

**[03:26]** Vamos ver quantos já foram executados aqui. Uma cacetada, hein? Cast Member já rodou. Categoria já rodou. Já rodou. Acabou? Tá quase acabando. Rodando. Excelente. Então, 372 testes já passaram em 8 segundos. Não é possível que foi só isso, né? Acho que o último foi 8 segundos. Ou tudo foram 8 segundos? Não, não é possível que foram 8 segundos. Tá meio errado essa conta aqui. Mas, ok. Ele não conta o tempo de subir o Spring. Ele só conta o tempo de dar a execução do teste em si. Perfeito. Então é isso. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Testes integrados do método findall do gateway de video pt 2](../m24-infrastructure-de-video/f330-m24-a25-testes-integrados-do-metodo-findall-do-gateway-de.md) · [Implementando o método existsByIds do genregateway](../m24-infrastructure-de-video/f330-m24-a27-implementando-o-metodo-existsbyids-do-genregateway.md) →
