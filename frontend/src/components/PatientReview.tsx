const reviews = [
  { label: "Excellent", value: 80, color: "bg-indigo-600" },
  { label: "Great", value: 60, color: "bg-green-500" },
  { label: "Good", value: 40, color: "bg-yellow-400" },
  { label: "Average", value: 25, color: "bg-sky-400" },
];

export default function PatientReview() {
  return (
    <div className="bg-white rounded-2xl p-6 shadow-sm border">
      <h2 className="font-semibold mb-4">Patients Review</h2>

      <div className="space-y-4">
        {reviews.map(r => (
          <div key={r.label}>
            <div className="flex justify-between text-sm mb-1">
              <span>{r.label}</span>
              <span>{r.value}%</span>
            </div>
            <div className="h-2 bg-slate-100 rounded-full">
              <div
                className={`h-2 rounded-full ${r.color}`}
                style={{ width: `${r.value}%` }}
              />
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
