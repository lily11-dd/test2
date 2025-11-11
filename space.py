<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>우주 팽창 시뮬레이션 (중3)</title>
  <style>
    :root{
      --bg:#0b1020; --panel:#111834; --sub:#1b2350; --text:#e9ecf6; --muted:#a7b0d9; --accent:#7aa2ff;
    }
    *{box-sizing:border-box;}
    body{margin:0; background:var(--bg); color:var(--text); font-family:system-ui, -apple-system, Segoe UI, Roboto, Noto Sans, sans-serif;}
    header{padding:14px 18px; background:linear-gradient(90deg, #0d1533, #0b1020); border-bottom:1px solid #222a55;}
    h1{margin:0; font-size:18px; font-weight:700; letter-spacing:0.2px;}
    main{display:grid; grid-template-columns: 320px 1fr; gap:14px; padding:14px;}
    .panel{background:var(--panel); border:1px solid #222a55; border-radius:14px; box-shadow:0 8px 24px rgba(0,0,0,.25);}
    .controls{padding:14px; display:flex; flex-direction:column; gap:14px;}
    .group{background:var(--sub); border:1px solid #243065; border-radius:12px; padding:12px;}
    .group h2{margin:0 0 10px; font-size:14px; color:var(--muted);}
    label{font-size:13px; color:var(--text); display:block; margin:8px 0 6px}
    input[type=range]{width:100%;}
    .row{display:flex; gap:8px; flex-wrap:wrap}
    button{background:var(--accent); color:#0c1228; border:none; border-radius:10px; padding:10px 12px; font-weight:700; cursor:pointer}
    button.secondary{background:#2b376e; color:var(--text)}
    .pill{padding:8px 10px; border-radius:999px; background:#222d63; font-size:12px; display:inline-block}
    select, input[type=checkbox]{accent-color:var(--accent);}
    select{width:100%; padding:8px 10px; border-radius:10px; background:#0f1636; color:var(--text); border:1px solid #243065}
    .canvas-wrap{position:relative;}
    canvas{width:100%; height:70vh; display:block; background:radial-gradient(1200px 800px at 40% 30%, #0e1738, #0b1020 70%); border:1px solid #222a55; border-radius:14px}
    .hud{position:absolute; left:12px; top:12px; font-size:12px; line-height:1.4; background:rgba(10,14,30,.6); border:1px solid rgba(60,80,150,.5); padding:10px; border-radius:10px; backdrop-filter: blur(6px)}
    .legend{position:absolute; right:12px; top:12px; font-size:12px; background:rgba(10,14,30,.6); border:1px solid rgba(60,80,150,.5); padding:10px; border-radius:10px;}
    .tip{font-size:12px; color:var(--muted)}
    footer{padding:10px 14px; color:var(--muted); font-size:12px}
    .kbd{font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace; background:#121a3c; border:1px solid #2a3775; border-bottom-width:2px; border-radius:8px; padding:2px 6px}
  </style>
</head>
<body>
  <header>
    <h1>우주 팽창 시뮬레이션 · Hubble 법칙 시각화 (중3)</h1>
  </header>
  <main>
    <section class="panel controls" aria-label="시뮬레이션 제어">
      <div class="group">
        <h2>실행</h2>
        <div class="row">
          <button id="btnPlay">▶︎ 재생</button>
          <button class="secondary" id="btnStep">⏭ 1단계</button>
          <button class="secondary" id="btnReset">↺ 초기화</button>
        </div>
        <div class="tip">캔버스를 클릭하면 새로운 은하가 추가됩니다. 드래그로 선택 은하 변경.</div>
      </div>
      <div class="group">
        <h2>모형 (scale factor a(t))</h2>
        <label for="model">팽창 모형</label>
        <select id="model">
          <option value="linear">선형 a(t)=1+kt (단순화)</option>
          <option value="matter">물질 우주 a(t)∝t<sup>2/3</sup></option>
          <option value="exp">가속 팽창 a(t)=e<sup>kt</sup></option>
        </select>
        <label for="H0">k (팽창률, 임의단위): <span id="H0Label">0.50</span></label>
        <input id="H0" type="range" min="0" max="1.5" step="0.01" value="0.50" />
        <label for="speed">시간 배속: <span id="speedLabel">1.0×</span></label>
        <input id="speed" type="range" min="0.1" max="3" step="0.1" value="1" />
        <label><input type="checkbox" id="showGrid" checked /> 우주 격자(공변 좌표) 표시</label>
        <label><input type="checkbox" id="stickMilkyWay" checked /> 우리은하(중심) 고정 보기</label>
      </div>
      <div class="group">
        <h2>수업 포인트</h2>
        <ul style="margin:0; padding-left:18px; line-height:1.6">
          <li>선택 은하까지의 거리 <span class="kbd">r</span> 가 멀수록 속도 <span class="kbd">v</span> 가 커짐 → <b>Hubble 법칙 v = H·r</b></li>
          <li>a(t)가 커질수록 모든 거리가 비율대로 늘어남 → <b>풍선 비유</b></li>
          <li>별 자체가 커지지 않음(국소 중력계는 고정) → 점 크기는 그대로</li>
        </ul>
      </div>
      <div class="group">
        <h2>빠른 활동 아이디어</h2>
        <ol style="margin:0; padding-left:18px; line-height:1.6">
          <li>H를 두 배로 바꾸면 같은 시간에 거리 변화가 어떻게 달라지는지 기록</li>
          <li>두 은하 A,B의 <span class="kbd">v/r</span> 계산값이 거의 같은지 비교</li>
          <li>모형을 바꿔(a(t)) 팽창 속도 변화를 질적으로 설명</li>
        </ol>
      </div>
    </section>

    <section class="panel canvas-wrap" aria-label="시뮬레이션 화면">
      <div class="hud" id="hud"></div>
      <div class="legend">선택 은하: 보라색 링 / 우리은하(원점): 노란 별</div>
      <canvas id="cv" width="1200" height="780" aria-label="우주 팽창 시뮬레이션 캔버스"></canvas>
    </section>
  </main>
  <footer>
    ⓘ 수업 팁: <span class="kbd">v = (ȧ/a) · r</span> 에서 <span class="kbd">H(t)=ȧ/a</span>. 이 앱의 k 슬라이더는 모형 속 <span class="kbd">H</span>의 크기를 조절하는 개념적 파라미터입니다.
  </footer>

  <script>
  // ====== 기본 상태 ======
  const cv = document.getElementById('cv');
  const ctx = cv.getContext('2d');
  const hud = document.getElementById('hud');
  const btnPlay = document.getElementById('btnPlay');
  const btnStep = document.getElementById('btnStep');
  const btnReset = document.getElementById('btnReset');
  const modelSel = document.getElementById('model');
  const H0 = document.getElementById('H0');
  const H0Label = document.getElementById('H0Label');
  const speed = document.getElementById('speed');
  const speedLabel = document.getElementById('speedLabel');
  const showGrid = document.getElementById('showGrid');
  const stickMilkyWay = document.getElementById('stickMilkyWay');

  let playing = false;
  let t = 1.0;       // 시간 (임의단위), matter 모형 등에서 0 방지 위해 1부터
  let dt = 0.016;    // 프레임 시간(초)와 비슷한 개념
  let scalePix = 120; // 1 공변단위(comoving) → 화면 픽셀 배율(초기)

  // 공변좌표(comoving) 은하 목록 (원점 기준)
  let galaxies = [];
  let selected = 0; // 선택 은하 인덱스 (0은 우리은하 제외)

  function randRange(a,b){return a + Math.random()*(b-a)}

  function seedGalaxies(){
    galaxies = [];
    // 우리은하(원점) — 별 아이콘으로 그림. 공변좌표 (0,0)
    galaxies.push({x:0, y:0, color:'#ffd86b', home:true});
    // 주변 은하 30개 정도 랜덤 배치 (공변거리 1.0~4.0)
    for(let i=0;i<30;i++){
      const r = randRange(1.0, 4.0);
      const th = randRange(0, Math.PI*2);
      galaxies.push({x:r*Math.cos(th), y:r*Math.sin(th), color:'#9bb3ff'});
    }
    // 눈에 띄는 참조 은하 4개 (방위별)
    const refs = [
      {x:2.0, y:0, color:'#ff9bd4'},
      {x:-2.5, y:0.6, color:'#a4ffcf'},
      {x:0.4, y:3.2, color:'#ffa4a4'},
      {x:-1.8, y:-2.6, color:'#c3a4ff'}
    ];
    galaxies.push(...refs);
    selected = 1; // 첫 은하 선택(원점 제외)
  }

  function reset(){
    t = 1.0; // 0 회피
    seedGalaxies();
  }

  // ====== 모형 정의 ======
  // 반환값: {a, adotOverA, label}
  function scaleModel(model, k, time){
    if(model==='linear'){
      // a(t) = 1 + k*(t-1)  (t=1에서 a=1)
      const a = 1 + k*(time-1);
      const adotOverA = k / Math.max(a, 1e-6); // H(t)=ȧ/a = k/a
      return {a, adotOverA, label:`선형 a=1+k(t-1)`};
    }
    if(model==='matter'){
      // a(t) ∝ t^{2/3} → 정확히는 a = t^{2/3}. H = (2/3)/t
      const a = Math.pow(time, 2/3);
      const adotOverA = (2/3)/time;
      // k는 시간 스케일 조정용으로 곱해줌
      return {a: a, adotOverA: adotOverA * k, label:`물질우주 a∝t^{2/3}`};
    }
    // exp
    // a(t) = exp(k*(t-1)), H = k
    const a = Math.exp(k*(time-1));
    const adotOverA = k;
    return {a, adotOverA, label:`가속 a=e^{k(t-1)}`};
  }

  // ====== 그리기 유틸 ======
  function toScreen(x, y, a){
    // 물리좌표 = a * 공변좌표. stickMilkyWay면 원점이 스크린 중앙
    // 중앙 기준 변환
    const cx = cv.width/2, cy = cv.height/2;
    const px = (a * x) * scalePix + cx;
    const py = (a * y) * scalePix + cy;
    return [px, py];
  }

  function drawStar(x, y, r, color){
    ctx.save();
    ctx.translate(x,y);
    ctx.fillStyle=color;
    ctx.beginPath();
    for(let i=0;i<5;i++){
      const ang = i*2*Math.PI/5 - Math.PI/2;
      const ang2 = ang + Math.PI/5;
      ctx.lineTo(Math.cos(ang)*r, Math.sin(ang)*r);
      ctx.lineTo(Math.cos(ang2)*r*0.5, Math.sin(ang2)*r*0.5);
    }
    ctx.closePath();
    ctx.fill();
    ctx.restore();
  }

  function drawGrid(a){
    // 공변 격자 그리기: 공변격자 간격 1 단위
    ctx.save();
    ctx.strokeStyle = 'rgba(170,190,255,0.16)';
    ctx.lineWidth = 1;
    const cx = cv.width/2, cy = cv.height/2;
    const maxR = 6; // 공변 범위
    for(let g=-maxR; g<=maxR; g++){
      // 세로선: x=g
      let p1 = toScreen(g, -maxR, a);
      let p2 = toScreen(g,  maxR, a);
      ctx.beginPath(); ctx.moveTo(p1[0], p1[1]); ctx.lineTo(p2[0], p2[1]); ctx.stroke();
      // 가로선: y=g
      p1 = toScreen(-maxR, g, a);
      p2 = toScreen( maxR, g, a);
      ctx.beginPath(); ctx.moveTo(p1[0], p1[1]); ctx.lineTo(p2[0], p2[1]); ctx.stroke();
    }
    ctx.restore();
  }

  function render(){
    // 배경
    ctx.clearRect(0,0,cv.width, cv.height);

    const k = parseFloat(H0.value);
    const mdl = modelSel.value;
    const {a, adotOverA, label} = scaleModel(mdl, k, t);

    // 격자
    if(showGrid.checked) drawGrid(a);

    // 은하들 그리기
    let sel = galaxies[selected] || galaxies[0];
    const origin = galaxies[0];

    galaxies.forEach((g, idx)=>{
      const [sx, sy] = toScreen(g.x, g.y, a);
      // 우리은하(원점)
      if(g.home){
        drawStar(sx, sy, 8, '#ffd86b');
      } else {
        ctx.beginPath();
        ctx.fillStyle = g.color || '#9bb3ff';
        ctx.arc(sx, sy, 4, 0, Math.PI*2);
        ctx.fill();
        if(idx===selected){
          // 선택 표시 링
          ctx.strokeStyle = '#c49bff';
          ctx.lineWidth = 2;
          ctx.beginPath(); ctx.arc(sx, sy, 9, 0, Math.PI*2); ctx.stroke();
          // 거리선
          const [ox, oy] = toScreen(0,0,a);
          ctx.strokeStyle = 'rgba(255,200,255,0.6)';
          ctx.setLineDash([6,6]);
          ctx.beginPath(); ctx.moveTo(ox, oy); ctx.lineTo(sx, sy); ctx.stroke();
          ctx.setLineDash([]);
        }
      }
    });

    // HUD 정보
    const r_phys = a * Math.hypot(sel.x, sel.y);
    const H = adotOverA; // H(t) = ȧ/a
    const v = H * r_phys; // Hubble 법칙
    hud.innerHTML = `
      <div><b>모형:</b> ${label}</div>
      <div><b>a(t):</b> ${a.toFixed(3)} &nbsp; <span class="pill">H(t)=ȧ/a = ${H.toFixed(3)}</span></div>
      <div><b>선택 은하까지 거리 r:</b> ${r_phys.toFixed(2)} (임의단위)</div>
      <div><b>허블 법칙 v=H·r ⇒</b> v ≈ ${v.toFixed(2)} (임의단위/초)</div>
      <div class="tip">※ 단위는 개념적 시각화를 위한 임의 단위입니다.</div>
    `;
  }

  function step(){
    const k = parseFloat(H0.value);
    const sp = parseFloat(speed.value);
    const mdl = modelSel.value;
    // 시간 진행
    t += dt * sp;
    // 선형 모형에서 a가 0 이하면 리셋 방지
    if(mdl==='linear' && (1 + k*(t-1)) <= 0.05){ t = 1.0; }
    render();
  }

  // ====== 이벤트 ======
  btnPlay.addEventListener('click', ()=>{
    playing = !playing;
    btnPlay.textContent = playing ? '⏸ 일시정지' : '▶︎ 재생';
  });
  btnStep.addEventListener('click', ()=>{ step(); });
  btnReset.addEventListener('click', ()=>{ reset(); render(); });

  H0.addEventListener('input', ()=>{ H0Label.textContent = parseFloat(H0.value).toFixed(2); render(); });
  speed.addEventListener('input', ()=>{ speedLabel.textContent = parseFloat(speed.value).toFixed(1)+"×"; render(); });
  modelSel.addEventListener('change', ()=>{ render(); });
  showGrid.addEventListener('change', ()=>{ render(); });

  // 마우스 상호작용: 클릭으로 은하 추가, 드래그로 가장 가까운 은하 선택
  cv.addEventListener('click', (e)=>{
    const rect = cv.getBoundingClientRect();
    const mx = e.clientX - rect.left;
    const my = e.clientY - rect.top;
    // 화면 좌표 → 공변좌표 역변환 (현재 a 사용)
    const k = parseFloat(H0.value);
    const {a} = scaleModel(modelSel.value, k, t);
    const cx = cv.width/2, cy = cv.height/2;
    const x = (mx - cx) / (a * scalePix);
    const y = (my - cy) / (a * scalePix);
    galaxies.push({x, y, color:'#9bb3ff'});
    selected = galaxies.length-1;
    render();
  });

  cv.addEventListener('mousedown', (e)=>{
    const rect = cv.getBoundingClientRect();
    const mx = e.clientX - rect.left;
    const my = e.clientY - rect.top;
    // 가장 가까운 은하 선택
    const k = parseFloat(H0.value);
    const {a} = scaleModel(modelSel.value, k, t);
    let best=-1, bestD=1e9;
    galaxies.forEach((g, idx)=>{
      const [sx, sy] = toScreen(g.x, g.y, a);
      const d = Math.hypot(sx-mx, sy-my);
      if(d < bestD){ bestD=d; best=idx; }
    });
    if(best>=0) selected = best;
    render();
  });

  // 애니메이션 루프
  function loop(){
    if(playing){ step(); }
    requestAnimationFrame(loop);
  }

  // 시작
  reset();
  render();
  loop();
  H0Label.textContent = parseFloat(H0.value).toFixed(2);
  speedLabel.textContent = parseFloat(speed.value).toFixed(1)+"×";
  </script>
</body>
</html>
