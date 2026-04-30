(function () {

    // создаем кнопку
    const btn = document.createElement("button");
    btn.innerText = "Copy Manga Images";

    // позиция на странице
    btn.style.position = "fixed";
    btn.style.top = "20px";
    btn.style.right = "20px";
    btn.style.zIndex = "9999";

    // добавляем CSS стиль
    const style = document.createElement("style");
    style.innerHTML = `
    .manga-copy-btn {
      --hover-shadows: 4px 4px 10px #121212, -4px -4px 10px #303030;
      --accent: fuchsia;
      letter-spacing: 0.1em;
      border: none;
      border-radius: 1.1em;
      background-color: #212121;
      cursor: pointer;
      color: white;
      padding: 0.5em 1em;
      transition: box-shadow ease-in-out 0.3s,
                  background-color ease-in-out 0.1s,
                  letter-spacing ease-in-out 0.1s,
                  transform ease-in-out 0.1s;
      box-shadow: 13px 13px 10px #1c1c1c,
                  -13px -13px 10px #262626;
    }

    .manga-copy-btn:hover {
      box-shadow: var(--hover-shadows);
    }

    .manga-copy-btn:active {
      box-shadow: var(--hover-shadows),
                  var(--accent) 0px 0px 30px 5px;
      background-color: var(--accent);
      transform: scale(0.95);
    }
    `;

    document.head.appendChild(style);

    btn.className = "manga-copy-btn";

    // действие кнопки
    btn.onclick = async () => {

        const links = [...new Set(
            [...document.querySelectorAll("img")]
                .map(i => i.src)
                .filter(src => src.includes("shiro.senkuro"))
        )].join("\n");

        await navigator.clipboard.writeText(links);

        btn.innerText = "Copied!";
        setTimeout(() => btn.innerText = "Copy Manga Images", 1500);
    };

    document.body.appendChild(btn);

})();