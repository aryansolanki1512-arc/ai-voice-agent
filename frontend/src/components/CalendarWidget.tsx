export default function CalendarWidget() {
  const days = ["Sa", "Su", "Mo", "Tu", "We", "Th", "Fr"];

  return (
    <div className="bg-white rounded-2xl p-6 shadow-sm border">
      <h2 className="font-semibold mb-4 flex justify-between">
        Calendar
        <span className="text-sm text-indigo-500">December</span>
      </h2>

      <div className="grid grid-cols-7 gap-2 text-center text-sm">
        {days.map(d => (
          <div key={d} className="text-slate-400">{d}</div>
        ))}

        {Array.from({ length: 31 }).map((_, i) => (
          <div
            key={i}
            className={`py-1 rounded-lg ${
              i + 1 === 21
                ? "bg-indigo-600 text-white"
                : "text-slate-600"
            }`}
          >
            {i + 1}
          </div>
        ))}
      </div>
    </div>
  );
}
