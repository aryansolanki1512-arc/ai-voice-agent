const requests = [
  { name: "Maria Sarafat", reason: "Cold" },
  { name: "Jhon Deo", reason: "Over sweating" },
];

export default function AppointmentRequest() {
  return (
    <div className="bg-white rounded-2xl p-6 shadow-sm border">
      <h2 className="font-semibold mb-4">Appointment Request</h2>

      <div className="space-y-4">
        {requests.map(r => (
          <div key={r.name} className="flex items-center justify-between">
            <div>
              <p className="font-medium">{r.name}</p>
              <p className="text-sm text-slate-500">{r.reason}</p>
            </div>

            <div className="flex gap-2">
              <button className="w-9 h-9 rounded-full bg-green-100 text-green-600">
                ✓
              </button>
              <button className="w-9 h-9 rounded-full bg-red-100 text-red-600">
                ✕
              </button>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
