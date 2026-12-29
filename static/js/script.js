document.addEventListener("DOMContentLoaded", () => {
  const descriptions = {
    "1. Caesar Key Phrase":"MONOALPHABETIC SUBSTITUTION\nBuild a 26-letter cipher alphabet from unique letters in the key phrase, followed by unused A-Z letters.",
    "2. Playfair Cipher":"POLYGRAPHIC SUBSTITUTION\nBuild a 5 x 5 matrix, combining I and J. Encrypt letter pairs using row, column, and rectangle rules. X is used for repeated letters and odd-length padding.",
    "3. Vigenere Cipher":"POLYALPHABETIC SUBSTITUTION\nRepeat the keyword and shift each English letter by its matching key letter. Spaces and punctuation do not consume key letters.",
    "4. Rail Fence Cipher":"TRANSPOSITION\nWrite the message in a zigzag across at least two rails, then read row by row.",
    "5. Simple Columnar":"TRANSPOSITION\nWrite the message in rows with keyword-length width, pad with X, then read columns in alphabetical keyword order. Ties go left to right."
  };
  const samples = {
    "1. Caesar Key Phrase": ["SECURITY","HELLO WORLD"],
    "2. Playfair Cipher": ["MONARCHY","INSTRUMENTS"],
    "3. Vigenere Cipher": ["LEMON","ATTACK AT DAWN"],
    "4. Rail Fence Cipher": ["3","WE ARE DISCOVERED"],
    "5. Simple Columnar": ["ZEBRA","WE ARE DISCOVERED"]
  };
  const $ = id => document.getElementById(id);
  const cipherInput=$("cipherInput"), key=$("keyInput"), message=$("messageInput");
  const visual=$("visualization");

  function current(){return cipherInput.value;}
  function updateKey(){
    const c=current(); key.type="text"; key.removeAttribute("min"); key.placeholder="Enter your key...";
    if(c.includes("Rail Fence")){ $("keyLabel").textContent="Number of rails"; $("keyHint").textContent="Whole number, at least 2"; key.type="number"; key.min="2"; key.step="1"; key.placeholder="Example: 3"; }
    else if(c.includes("Vigenere")){ $("keyLabel").textContent="Vigenere keyword"; $("keyHint").textContent="English letters A-Z only"; }
    else if(c.includes("Playfair")){ $("keyLabel").textContent="Playfair keyword"; $("keyHint").textContent="I and J share one cell"; }
    else if(c.includes("Columnar")){ $("keyLabel").textContent="Columnar keyword"; $("keyHint").textContent="English letters A-Z only"; }
    else{ $("keyLabel").textContent="Key phrase"; $("keyHint").textContent="Repeated letters are removed"; }
  }
  function choose(name){
    cipherInput.value=name; $("cipherTitle").textContent=name.split(". ").slice(1).join(". ");
    $("description").textContent=descriptions[name];
    document.querySelectorAll(".cipher-choice").forEach(b=>b.classList.toggle("active",b.dataset.cipher===name));
    updateKey(); draw();
  }
  function table(rows,cols){
    visual.replaceChildren(); const grid=document.createElement("div"); grid.className="visual-grid"; grid.style.gridTemplateColumns=`repeat(${cols},28px)`;
    rows.flat().forEach(ch=>{const cell=document.createElement("span");cell.className="visual-cell";cell.textContent=ch||"·";grid.appendChild(cell);});visual.appendChild(grid);
  }
  function draw(){
    const c=current(), k=key.value.trim(), msg=message.value;
    visual.replaceChildren();
    if(!k||!msg){const p=document.createElement("div");p.className="placeholder";p.textContent="Enter a key and message to see the visual explanation.";visual.appendChild(p);return;}
    if(c.includes("Caesar Key Phrase")){
      const unique=[...new Set(k.toUpperCase().replace(/[^A-Z]/g,""))];
      const alphabet=unique.concat([... "ABCDEFGHIJKLMNOPQRSTUVWXYZ"].filter(x=>!unique.includes(x)));
      const line=document.createElement("div");line.className="visual-line";
      alphabet.forEach(ch=>{const s=document.createElement("span");s.className="visual-chip";s.textContent=ch;line.appendChild(s);});visual.appendChild(line);
      $("visualIntro").textContent="Cipher alphabet generated from your key phrase.";
    }else if(c.includes("Playfair")){
      const letters=[...new Set(k.toUpperCase().replace(/J/g,"I").replace(/[^A-Z]/g,""))];
      "ABCDEFGHIKLMNOPQRSTUVWXYZ".split("").forEach(ch=>{if(!letters.includes(ch))letters.push(ch);});
      table(Array.from({length:5},(_,i)=>letters.slice(i*5,i*5+5)),5);
      $("visualIntro").textContent="5 × 5 Playfair matrix. I and J share one cell.";
    }else if(c.includes("Vigenere")){
      const line=document.createElement("div");line.className="visual-line";
      [...k.toUpperCase()].forEach(ch=>{const s=document.createElement("span");s.className="visual-chip";s.textContent=ch;line.appendChild(s);});visual.appendChild(line);
      $("visualIntro").textContent="The keyword repeats over alphabetic characters; spaces and punctuation do not use key letters.";
    }else if(c.includes("Rail Fence")){
      const n=Number(k), chars=[...msg].slice(0,45);
      if(!Number.isInteger(n)||n<2||n>20){$("visualIntro").textContent="Enter a whole number of rails from 2 to 20.";return;}
      const rows=Array.from({length:n},()=>Array(chars.length).fill(""));
      let r=0,d=1;chars.forEach((ch,i)=>{rows[r][i]=ch===" "?"␠":ch;r+=d;if(r===0||r===n-1)d=-d;});
      table(rows,Math.max(chars.length,1));$("visualIntro").textContent="Zigzag placement preview, showing up to 45 characters.";
    }else if(c.includes("Columnar")){
      const width=k.length,chars=[...msg].slice(0,70);
      if(width>20){$("visualIntro").textContent="Use a keyword of 20 characters or fewer for this preview.";return;}
      while(chars.length%width)chars.push("X");
      const rows=[];for(let i=0;i<chars.length;i+=width)rows.push(chars.slice(i,i+width));
      table(rows,width);$("visualIntro").textContent=`Rows are arranged using a column width of ${width}.`;
    }
  }
  document.querySelectorAll(".cipher-choice").forEach(b=>b.addEventListener("click",()=>choose(b.dataset.cipher)));
  key.addEventListener("input",draw);message.addEventListener("input",()=>{$("charCount").textContent=`${message.value.length} characters`;draw();});
  $("sampleButton").addEventListener("click",()=>{const s=samples[current()];key.value=s[0];message.value=s[1];updateKey();$("charCount").textContent=`${message.value.length} characters`;draw();});
  $("clearButton").addEventListener("click",()=>{key.value="";message.value="";$("charCount").textContent="0 characters";draw();key.focus();});
  const copy=$("copyButton");
  if(copy)copy.addEventListener("click",async()=>{const out=$("outputField");try{await navigator.clipboard.writeText(out.value);copy.textContent="Copied!";}catch(e){out.select();const ok=document.execCommand("copy");copy.textContent=ok?"Copied!":"Select and copy";}setTimeout(()=>copy.textContent="Copy result",1600);});
  $("cipherForm").addEventListener("submit",e=>{if(!message.value.trim()||!key.value.trim()){e.preventDefault();alert("Please enter both a message and the required key.");}});
  $("charCount").textContent=`${message.value.length} characters`;updateKey();draw();
});
