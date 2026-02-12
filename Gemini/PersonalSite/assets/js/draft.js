(function () {
  const PASSWORD = 'An@k1n@1138';
  const DIV_BACKGROUND_COLOR = 'black';
  const DIV_ID = 'draft_div';
  const INPUT_ID = 'draft_input';

  const createDiv = () => {
    const div = document.createElement('div');
    div.id = DIV_ID;
    div.style.display = 'flex';
    div.style.justifyContent = 'center';
    div.style.alignItems = 'center';
    div.style.position = 'fixed';
    div.style.top = 0;
    div.style.left = 0;
    div.style.width = '100%';
    div.style.height = '100%';
    div.style.backgroundColor = DIV_BACKGROUND_COLOR;

    return div;
  };
  const createH1 = () => {
    const e = document.createElement("h1");
    e.textContent = `Warning: Drafts here!!!`
    return e
  };
  const createLabel = (e) => {
    const t = document.createElement("label");
    t.innerHTML = `In case you're still supposed to read them, Type the password then hit <strong>Enter</strong>
    <br><sub>If you don't remember the password. Devtools are your friends.</sub>`
    t.style.display = "block"
    t.style.marginBottom = "1rem"
    t.htmlFor = e
    return t
  };
  const removeDiv = () => {
    const div = document.getElementById(DIV_ID);
    div.remove();
  };

  const handleSubmit = event => {
    event.preventDefault();
    const inputPassword = document.getElementById(INPUT_ID).value;
    if (inputPassword === PASSWORD) {
      removeDiv();
    }
  };

  const createForm = () => {
    const form = document.createElement('form');
    form.addEventListener('submit', handleSubmit);
    return form;
  };

  const createInput = () => {
    const input = document.createElement('input');
    input.id = INPUT_ID;
    input.type = 'password';
    input.autocomplete = 'one-time-code';
    input.placeholder = 'Password';
    return input;
  };

  const main = () => {
    const div = createDiv();
    const form = createForm();
    const input = createInput();
    const h1 = createH1();
    const label = createLabel(h1);
    form.appendChild(h1);
    form.appendChild(label);
    form.appendChild(input);
    div.appendChild(form);
    document.body.appendChild(div);
  };

  main();
})();