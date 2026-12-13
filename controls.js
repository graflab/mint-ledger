let generation=0;
$('input').onchange=async e=>{
  const file=e.target.files[0]; if(!file)return;
  const id=++generation;
  try{
    if(file.size>2*1024*1024)throw Error('Choose one response smaller than 2 MB.');
    const raw=await file.text();if(id!==generation)return;
    let saved;try{saved=JSON.parse(raw)}catch{throw Error('The file is not valid JSON.')}
    const val=analyze(saved);
    const fixture=saved.included.some(t=>String(t?.id).startsWith('solana_Illustration'));
    draw({...val,source:fixture?'Illustration · synthetic data':'Local file · origin unverified',stamp:new Date().toISOString()});
    $('note').textContent=fixture?'This is an invented example.':'Local import. Verify the file source and observation date before quoting. The time above is the import time.';
  }catch(err){$('note').textContent=err.message+' Previous view retained.'}
  finally{if(id===generation)e.target.value=''}
};
$('reset').onclick=()=>{generation++;draw(illustration);$('note').textContent='Invented example restored. No live observations.'};
draw(illustration);
