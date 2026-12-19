export async function submitOrder(customerId, items) {
  const r = await fetch("/api/orders", {method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify({customer_id: customerId, items})});
  return r.json();
}
