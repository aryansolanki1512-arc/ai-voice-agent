export default function Sidebar() {
  return (
    <aside className="w-64 bg-white shadow-lg p-6 h-screen">
      {/* Admin Profile */}
      <div className="flex flex-col items-center mb-10">
        {/* Letter Avatar */}
        <div className="w-16 h-16 rounded-full bg-indigo-500 flex items-center justify-center text-white text-xl font-semibold shadow-md">
          A
        </div>

        <h2 className="mt-4 font-semibold text-slate-800">Admin</h2>
        <p className="text-sm text-slate-500">AI Voice System</p>
      </div>

      {/* Navigation */}
      <nav className="space-y-3">
        <MenuItem label="Dashboard" active />
        <MenuItem label="Appointments" />
        <MenuItem label="Analytics" />
        <MenuItem label="Settings" />
      </nav>
    </aside>
  );
}

function MenuItem({
  label,
  active,
}: {
  label: string;
  active?: boolean;
}) {
  return (
    <div
      className={`px-4 py-2 rounded-lg cursor-pointer font-medium transition
        ${
          active
            ? "bg-indigo-50 text-indigo-600"
            : "text-slate-600 hover:bg-slate-100"
        }`}
    >
      {label}
    </div>
  );
}
