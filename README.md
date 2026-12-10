# Respostas

1.1 Porque o ModelForm monta os campos a partir do Model, já com os validators, e o Admin também usa um ModelForm por baixo. Se redeclarar o campo, label, max_length e widget deixam de vir do model, e um validator posto ali só vale naquele form, o Admin não pega.

1.2 O validator só recebe o valor e lança erro se estiver errado, e dá pra usar em qualquer model ou form. O clean_<campo>() é do form e o que ele retorna vira o valor do campo. O passo 4 precisa mudar o título, e o retorno de um validator é ignorado.

1.3 Porque se o link digitado for inválido ele nem entra no cleaned_data, aí cleaned_data["link"] daria KeyError. O get só devolve None.

1.4 A data seria calculada uma vez, quando o módulo é importado. Com o servidor ligado há dias ele continuaria achando que hoje é o dia em que subiu e aceitaria datas que já passaram.

1.5 Porque o HTML fica no navegador, dá pra apagar o atributo no DevTools ou mandar a requisição direto sem formulário. O required e o max_length só ajudam o usuário.

2.1 Estáticos são os arquivos do próprio sistema (CSS, JS, imagens do layout), vão no git. Mídia é o que o usuário envia com o sistema rodando e fica em media/. No banco vai só o caminho, tipo banners/banner.png, o arquivo fica na pasta.

2.2 Testei e o evento foi salvo normalmente, só que sem banner. Sem o enctype o navegador manda como application/x-www-form-urlencoded, vai só o nome do arquivo (banner=banner.png) e o request.FILES chega vazio. Não aparece erro porque o banner é opcional, pro form é como se nada tivesse sido escolhido.

2.3 Passa sozinha, o get_form_kwargs() coloca request.POST e request.FILES no form quando é POST. Numa view em função eu teria que escrever EventModelForm(request.POST, request.FILES).

2.4 events/event_detail.html e events/event_confirm_delete.html. O objeto aparece no contexto como event e também como object.

2.5 GET é só pra consultar. Se excluísse no GET, um link clicado sem querer, um robô ou uma imagem em outro site apontando pra URL apagaria o evento. O POST passa pelo token CSRF.

3.1 São os campos ocultos (TOTAL_FORMS, INITIAL_FORMS, MIN_NUM_FORMS, MAX_NUM_FORMS) que dizem ao Django quantos formulários vieram. Tirei do template e salvei com um ingresso preenchido: nada é gravado, os campos de ingresso somem da tela e só aparece "Por favor, envie ao menos 1 formulário.". Sem o TOTAL_FORMS o Django conta zero formulários, e o erro do validate_min fica no lugar do aviso de ManagementForm.

3.2 Na criação o formset nasce sem evento (self.object é None), então ele usa um Event vazio, sem id. Apontando pro evento que acabou de ser salvo, os ingressos recebem o event_id certo.

3.3 Que o evento e os ingressos são salvos juntos ou nada é salvo. Sem ele, se desse erro no meio dos ingressos o evento ficaria gravado sem ingresso ou só com parte deles.

3.4 Porque o form_valid() do CreateView/UpdateView salvaria o form de novo. Como já salvei dentro da transação, só falta redirecionar.

3.5 Porque o Python procura os métodos da esquerda pra direita, então o form_valid() e o get_context_data() do mixin passam na frente. Se o CreateView viesse primeiro, o evento seria salvo sem olhar o formset. Na criação self.object é None.

3.6 Não, formset é pra vários registros. Na view eu criaria o EventModelForm com prefix="event" e um EventDetailsForm com prefix="details", pro nome dos campos não bater, e mandaria os dois pro template. Se os dois forem válidos, salvo o evento, faço details = details_form.save(commit=False), coloco details.event = evento e chamo details.save(), dentro de transaction.atomic().

4.1 Autenticação é saber quem é o usuário: login, logout, cadastro e o LoginRequiredMixin na criação. Autorização é o que ele pode fazer: o AuthorRequiredMixin no editar e excluir e o if do autor no detalhe.

4.2 Cookie é um dado guardado no navegador e mandado em toda requisição. Sessão são os dados guardados no servidor, na tabela django_session. Depois do login aparecem csrftoken e sessionid, e o sessionid guarda só uma chave aleatória de 32 caracteres que aponta pra sessão, nada de usuário ou senha.

4.3 Porque sair muda coisa no servidor, e com link qualquer página poderia deslogar a pessoa. Usando um link (GET) em /logout/ dá erro 405 Method Not Allowed.

4.4 O ModelForm comum grava a senha em texto puro. No login o Django faz o hash do que foi digitado e compara com o que está no banco, e nunca bate. O UserCreationForm usa set_password(), que salva o hash.

4.5 Esconder o botão não impede ninguém de digitar a URL, quem barra é a view. O usuário B recebe 403 Forbidden. O visitante em /events/new/ é mandado pra /login/?next=/events/new/.

4.6 Pra ninguém escolher o autor. Se fosse campo do form daria pra criar evento no nome de outra pessoa, e o request.user vem da sessão. O editable=False tira o campo dos ModelForms e do Admin.
