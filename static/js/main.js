async function refreshInventory(){
  const res = await fetch('/inventory');
  if(!res.ok) return;
  const items = await res.json();
  const tbody = document.querySelector('#inventoryTable tbody');
  tbody.innerHTML = '';
  for(const i of items){
    const tr = document.createElement('tr');
    tr.dataset.id = i.id;
    tr.innerHTML = `<td>${i.id}</td><td>${i.product_name}</td><td>${i.brands||''}</td><td>$${(i.price||0).toFixed(2)}</td><td>${i.stock||0}</td><td><button class="btn btn-sm btn-outline-secondary viewBtn">View</button> <button class="btn btn-sm btn-outline-danger deleteBtn">Delete</button></td>`;
    tbody.appendChild(tr);
  }
}

document.getElementById('refreshBtn').addEventListener('click', refreshInventory);

document.getElementById('addSubmit').addEventListener('click', async ()=>{
  const form = document.getElementById('addForm');
  const data = Object.fromEntries(new FormData(form).entries());
  data.price = parseFloat(data.price||0);
  data.stock = parseInt(data.stock||0);
  const res = await fetch('/inventory', { method: 'POST', headers: {'Content-Type':'application/json'}, body: JSON.stringify(data) });
  if(res.ok){
    refreshInventory();
    const modal = bootstrap.Modal.getInstance(document.getElementById('addModal'));
    modal.hide();
  } else {
    alert('Failed to add item');
  }
});

document.getElementById('findForm').addEventListener('submit', async (e)=>{
  e.preventDefault();
  const data = Object.fromEntries(new FormData(e.target).entries());
  const params = new URLSearchParams(data);
  const res = await fetch('/inventory/find?'+params.toString());
  if(res.status===201){
    refreshInventory();
    alert('Added from OpenFoodFacts');
  } else {
    const text = await res.text();
    alert('Failed: '+text);
  }
});

document.addEventListener('click', async (e)=>{
  if(e.target.matches('.deleteBtn')){
    const tr = e.target.closest('tr');
    const id = tr.dataset.id;
    if(confirm('Delete item '+id+'?')){
      const res = await fetch('/inventory/'+id, {method:'DELETE'});
      if(res.ok) refreshInventory();
    }
  }
  if(e.target.matches('.viewBtn')){
    const tr = e.target.closest('tr');
    const id = tr.dataset.id;
    const res = await fetch('/inventory/'+id);
    if(res.ok){
      const json = await res.json();
      alert(JSON.stringify(json, null, 2));
    }
  }
});

// initial load
refreshInventory();
