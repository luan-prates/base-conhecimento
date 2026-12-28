---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Armazenamento e nuvem"
aula: 5
titulo: "Teste de integração deletar arquivos"
duracao: "03:18"
status: transcrita
conteudo_id: 9007
video_id: "f7e6e788-2b0c-445f-8520-9016c0851fc1"
temas: []
---

# Teste de integração deletar arquivos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Armazenamento e nuvem](f338-m30-armazenamento-e-nuvem.md)

← [Teste de integração upload arquivos](../m30-armazenamento-e-nuvem/f338-m30-a04-teste-de-integracao-upload-arquivos.md) · [Criar bucket e criar conta de servico na google cloud plataform](../m30-armazenamento-e-nuvem/f338-m30-a06-criar-bucket-e-criar-conta-de-servico-na-google.md) →

## Transcrição

**[00:00]** o que a gente tem que fazer agora é deletar também o arquivo, fazer o nosso teste para verificar como está o processo de deletar o arquivo, você vê esse nosso class PowerStorage, ele está deletando o arquivo com sucesso então o que a gente vai fazer aqui, eu posso repetir esse mesmo processo que a gente fez aqui, eu quero mostrar também que o upload funcionou certinho, veja aqui dentro do storage, app, vídeos, que foi o path que a gente passou, ele criou o path aqui e está aqui, bonitinho, que é a coisa com o path que a gente passou, então está tudo certo ok, então vamos agora fazer o nosso teste para deletar, então para deletar o processo mesmo eu tenho que criar um arquivo fake, aí eu posso fazer o upload e deletar ele na própria classe, ou seja, fazer o upload direto sem reutilizar o teste que a gente fez anterior e eu também poderia pegar esse mesmo arquivo aqui e encadear um teste no outro, ou seja, fazer o teste, deletar, esperar o teste de upload, seria um processo interessante, possível, mas eu vou fazer algo mais prático, eu vou criar aqui o nosso teste para deletar, teste, deletar então para deletar eu vou criar um arquivo, o compile, vamos ver, não preciso testar ele de novo, ou seja, ele recriou o método de cima, é bom também, bom que não precisa copiar só que aqui ele fez o upload e aqui ele está deletando, só que eu vou simplificar isso aqui então eu crio um arquivo fake, vou fazer o upload dele, vou chamar até de file para ficar um nome mais limpo

**[01:40]** vamos chamar de store, vamos armazenar para dentro de videos, e aqui eu tenho o path, onde esse cara foi armazenado uma vez que eu tenho o path, eu crio o nosso new file storage, chamo o method delete e agora eu estou verificando se este arquivo aqui não existe mais, então o teste ele é isso, bem simples, então eu crio um arquivo fake faço o upload dele, depois que eu faço o upload, deleto ele e eu verifico se esse arquivo não existe mais ctrl alt f e passou com sucesso, então o nosso processo de delete funcionou com sucesso só para finalizar aqui, o que a gente pode fazer também, se a gente olhar aqui nos arquivos, como eu já mostrei ele acabou, toda vez que eu for dar um teste aqui, ele vai criar um arquivo fake aqui, embora um arquivo bem leve é interessante a gente deletar ele depois que eu faço esse processo aqui para deletar eu poderia utilizar essa mesma lógica daqui, mas a gente estaria utilizando dois recursos que a gente está trabalhando de teste aqui, no mesmo teste, então é interessante a gente trabalhar algo que ainda não foi testado ou seja, que não precisa ser testado na verdade, o que eu posso fazer?

**[02:48]** eu vou deletar o arquivo, então eu pego o nosso storage, delete, file path vou deletar esse direto do storage, para a gente garantir que vai funcionar certinho vou rodar esse teste aqui, então vou dar um ctrl alt f, rodei o teste veja que dentro de vídeo está vazio, então independente da quantidade de vezes que eu rodo o teste agora ele cria os arquivos que precisa criar, verifica tudo e depois remove isso é bem importante para a gente manter sem arquivos órfãos aqui no nosso projeto

---

← [Teste de integração upload arquivos](../m30-armazenamento-e-nuvem/f338-m30-a04-teste-de-integracao-upload-arquivos.md) · [Criar bucket e criar conta de servico na google cloud plataform](../m30-armazenamento-e-nuvem/f338-m30-a06-criar-bucket-e-criar-conta-de-servico-na-google.md) →
