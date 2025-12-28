import { useEffect, useState } from "react";
import { fetchAppointments } from "../services/api";

export default function TodayAppointments() {
  const [appointments, setAppointments] = useState<any[]>([]);

  useEffect(() => {
    fetchAppointments().then(setAppointments);
  }, []);

  return (
    <div className="bg-indigo-50 rounded-2xl p-6">
      <h2 className="font-semibold mb-4">Today Appointment</h2>

      <div className="space-y-4">
        {appointments.map((a, i) => (
          <div
            key={i}
            className="flex items-center justify-between bg-white rounded-xl p-4 shadow"
          >
            <div>
              <p className="font-medium">{a.name}</p>
              <p className="text-sm text-slate-500">{a.diagnosis}</p>
            </div>

            <span className="px-3 py-1 text-sm bg-indigo-100 text-indigo-600 rounded-full">
              {a.time}
            </span>
          </div>
        ))}
      </div>
    </div>
  );
}
