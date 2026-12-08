(function(){
  var year=document.getElementById('copyright-year');
  if(year)year.textContent=String(new Date().getFullYear());
})();
(function(){
  var btn=document.querySelector('.menu-toggle');
  var list=document.getElementById('primary-menu');
  if(!btn||!list)return;
  btn.addEventListener('click',function(){
    var open=list.classList.toggle('open');
    btn.setAttribute('aria-expanded',open?'true':'false');
  });
})();
