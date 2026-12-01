(function(){
  var btn=document.querySelector('.menu-toggle');
  var list=document.getElementById('primary-menu');
  if(!btn||!list)return;
  btn.addEventListener('click',function(){
    var open=list.classList.toggle('open');
    btn.setAttribute('aria-expanded',open?'true':'false');
  });
})();
