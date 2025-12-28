export default function Header() {
  return (
    <header className="h-16 bg-white shadow-sm flex items-center justify-between px-6">
      <h1 className="text-xl font-semibold">Dashboard</h1>

      <div className="flex items-center gap-4">
        <input
          placeholder="Search"
          className="px-4 py-2 rounded-lg bg-slate-100 focus:outline-none"
        />
        <div className="w-9 h-9 rounded-full bg-primary text-white flex items-center justify-center">
          A
        </div>
      </div>
    </header>
  );
}
