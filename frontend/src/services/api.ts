export async function fetchAppointments() {
  const res = await fetch("http://localhost:8000/api/v1/admin/appointments");
  return res.json();
}
