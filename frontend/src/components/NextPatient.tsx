import ActionButton from "./ActionButton";

export default function NextPatient() {
  return (
    <div className="bg-white rounded-2xl p-6 shadow-sm border">
      <h2 className="font-semibold mb-4">Next Patient Details</h2>

      <div className="flex items-center gap-4 mb-4">
        <div className="w-12 h-12 rounded-full bg-indigo-100 flex items-center justify-center text-indigo-600">
          👤
        </div>
        <div>
          <p className="font-semibold">Sanath Deo</p>
          <p className="text-sm text-slate-500">Health Checkup</p>
        </div>
      </div>

      <div className="grid grid-cols-2 gap-3 text-sm mb-4 text-slate-600">
        <p>D.O.B: 15 Jan 1989</p>
        <p>Sex: Male</p>
        <p>Height: 172 cm</p>
        <p>Weight: 59 kg</p>
      </div>

      <div className="flex gap-2 mb-5">
        <span className="px-3 py-1 rounded-full bg-orange-100 text-orange-600 text-xs">
          Asthma
        </span>
        <span className="px-3 py-1 rounded-full bg-blue-100 text-blue-600 text-xs">
          Hypertension
        </span>
        <span className="px-3 py-1 rounded-full bg-red-100 text-red-600 text-xs">
          Fever
        </span>
      </div>

      {/* 🔥 ATTRACTIVE ACTIONS */}
      <div className="flex gap-3">
        <ActionButton label="Call" icon="📞" />
        <ActionButton label="Chat" icon="💬" variant="secondary" />
      </div>
    </div>
  );
}
