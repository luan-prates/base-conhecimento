---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "SOLID na prática - Princípios e aplicações em design de software"
modulo: "SRP"
aula: 7
titulo: "File Upload Service"
duracao: "05:39"
status: transcrita
conteudo_id: 15418
video_id: "32ac00b6-c92f-4277-994e-42de9ab9b258"
temas: []
---

# File Upload Service

[Full Cycle 4.0](../../00-full-cycle-4.md) › [SOLID na prática - Princípios e aplicações em design de software](../f413-solid-na-pratica-principios-e-aplicacoes-em.md) › [SRP](f413-m03-srp.md)

← [Checkout simplificado](../m03-srp/f413-m03-a06-checkout-simplificado.md) · [Quebrando SRP em pequenas nuances](../m03-srp/f413-m03-a08-quebrando-srp-em-pequenas-nuances.md) →

## Transcrição

**[00:00]** e aqui pessoal, voltando no exemplo anterior, a gente falou de um exemplo de checkout, mas olha só que interessante esse caso aqui se você olhar, ele é bem similar, esse cara ele é um file upload service, ou seja, eu tenho que fazer um upload de arquivo, então eu vou receber um buffer que é um arquivo, e eu tenho um local pra onde esse arquivo vai ser armazenado, porém pra fazer o upload de arquivo, e eu tenho um local para onde esse arquivo vai ser armazenado. Porém, para fazer o upload de arquivo, o que eu preciso fazer aqui nesse caso? Eu preciso compactar o arquivo e depois enviar esse arquivo para o meu destino. E nesse momento aqui, se você perceber, eu criei um método de compress file pra eu comprimir meu arquivo. Então, se você começa a olhar aqui e falar assim, poxa, mas essa classe aqui tá melhor do que as outras porque o upload que em tese aqui ele é um orquestrador, ele só tá fazendo o upload porque a compressão do arquivo tá separado num método diferente.

**[01:13]** Logo, eu caio mais ou menos nos exemplos corretos que a gente acabou falando antes. Mas na realidade não, porque o nosso grande ponto aqui não está necessariamente no método. Está na responsabilidade do componente como um todo, que nesse caso é o meu FileUploadService. O meu UploadService, que deveria apenas, de forma geral, fazer o upload, ele está fazendo a compressão. E pra ele comprimir, apesar dele ter segregado isso num método privado pra comprimir no arquivo, ainda assim o meu File Upload Service ele tem motivos diferentes pra mudar. Porque se em algum momento eu precisar mudar o formato de compressão do meu arquivo, o que que vai acontecer? Eu vou ter que mexer no Upload Service, que tem o objetivo de fazer upload, não de comprimir os arquivos. Não que o Uplo upload file não use a compressão, mas ele usa um outro componente, tá? Que não é responsabilidade dele.

**[02:12]** A responsabilidade do upload é fazer o upload e, obviamente, usar componentes externos para que ele consiga realizar essa tarefa. Então, nesse nosso caso aqui, vamos olhar aqui, por exemplo, o nosso file upload service. Então, se eu for aqui nesse exemplo, eu já tenho algo um pouco diferente. Se você olhar, eu tenho uma classe específica de um File Compressor. Então, nesse tipo de caso aqui, no final das contas, o que acontece para mim? Esse rapaz aqui, essa minha classe, ela é responsável por comprimir arquivos. E, obviamente, eu poderia ter várias dessas, com diversas estratégias para eu comprimir tipos de arquivos diferentes, e etc., não é o ponto que eu estou querendo trazer aqui. Se você olhar aqui, eu tenho uma classe que serve apenas para eu fazer o upload do arquivo.

**[03:02]** Eu chamei de Cloud Uploader, onde eu recebo um arquivo, recebo o destino e envio o arquivo. Nesse meu caso do File Upload Service, o que ele é nesse caso? Um orquestrador. Então, se ele acaba sendo um orquestrador, ele recebe o compressor, ele recebe o uploader, e aí ele realiza o upload. Então, como é que aqui fica? Ele comprime o arquivo através do compressor e faz o upload através do uploader. Mas se você perceber, os componentes que estão sendo utilizados aqui nesse caso, são componentes distintos, com responsabilidades e razões de mudanças diferentes.

**[03:48]** Percebe a diferença, pessoal? Então, pense sempre em componentizar e trabalhar com as dependências caindo no construtor é algo muito básico e claro da orientação a objetos e que faz parte também dos princípios do Solid. Então, toda vez que você olhar aqui, dá uma sensação interessante, porque o meu Fire Upload Service precisa realmente fazer o upload, mas ele não precisa saber fazer o upload, ele precisa fazer o upload, porque quem tem que saber de fazer, saber como fazer o upload, é um componente específico para fazer o upload. E aí eu poderia ter um Cloud Uploader, eu poderia ter um Cloud da AWS, um Cloud da Google, não interessa quais tipos de componentes.

**[04:38]** Basta eu trocar e eu estou fazendo ali, em tempo de execução, o upload para onde eu quiser. Mas, novamente, tome muito cuidado com os famosos services, porque service é algo tão genérico que dá a impressão que ele faz tudo. Mas fazer tudo não significa saber de tudo. Significa, na maioria das vezes, orquestrar tudo. Então, esse caso, novamente, é um orquestrador. Ele faz tudo, entre aspas, mas ele não sabe de tudo. Ele só reutiliza casos externos aqui. Fechou? Então, mais um exemplo para a conta. E a gente vai começar a trazer com alguns exemplos um pouquinho mais sutis para a gente entender essas diferentes razões para mudanças.

**[05:28]** Esse primeiro passo que a gente fez foi muito focado em orquestração. E eu espero que você tenha entendido a minha ideia principal aqui. Então, vamos nessa, pessoal.

---

← [Checkout simplificado](../m03-srp/f413-m03-a06-checkout-simplificado.md) · [Quebrando SRP em pequenas nuances](../m03-srp/f413-m03-a08-quebrando-srp-em-pequenas-nuances.md) →
