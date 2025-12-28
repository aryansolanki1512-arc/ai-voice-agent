type ActionButtonProps = {
  label: string;
  icon: React.ReactNode;
  variant?: "primary" | "secondary";
};

export default function ActionButton({
  label,
  icon,
  variant = "primary",
}: ActionButtonProps) {
  const base =
    "flex items-center justify-center gap-2 px-4 py-2 rounded-full text-sm font-medium transition-all";

  const styles =
    variant === "primary"
      ? "bg-indigo-600 text-white hover:bg-indigo-700 shadow-md hover:shadow-lg"
      : "bg-indigo-50 text-indigo-600 hover:bg-indigo-100";

  return (
    <button className={`${base} ${styles}`}>
      <span className="text-lg">{icon}</span>
      {label}
    </button>
  );
}
