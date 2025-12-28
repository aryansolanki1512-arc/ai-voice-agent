import StatCard from "../components/StatCard";
import AppointmentChart from "../components/AppointmentChart";
import TodayAppointments from "../components/TodayAppointments";
import NextPatient from "../components/NextPatient";

import PatientReview from "../components/PatientReview";
import AppointmentRequest from "../components/AppointmentRequest";
import CalendarWidget from "../components/CalendarWidget";

export default function Dashboard() {
  return (
    <div className="space-y-6">

      {/* =======================
          TOP STATS
      ======================= */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <StatCard title="Total Appointments" value="2000+" />
        <StatCard title="Today Patient" value="068" />
        <StatCard title="Today Appointments" value="085" />
      </div>

      {/* =======================
          MIDDLE SECTION
      ======================= */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Chart */}
        <div className="bg-white rounded-2xl shadow p-6">
          <h2 className="font-semibold mb-4">
            Patients Summary December 2021
          </h2>
          <AppointmentChart />
        </div>

        {/* Today Appointment */}
        <TodayAppointments />

        {/* Next Patient Details */}
        <NextPatient />
      </div>

      {/* =======================
          🔥 BOTTOM SECTION 🔥
          Patient Review | Appointment Request | Calendar
      ======================= */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <PatientReview />
        <AppointmentRequest />
        <CalendarWidget />
      </div>

    </div>
  );
}
