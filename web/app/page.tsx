/**
 * Milestone 0 placeholder home page.
 *
 * This just confirms the app is running and styled correctly. Milestone 1
 * (Auth + Organization) will turn this into a real landing page that
 * redirects to /login or the dashboard depending on session state.
 */
export default function HomePage() {
  return (
    <main className="flex min-h-screen flex-col items-center justify-center gap-2 p-8 text-center">
      <h1 className="text-3xl font-semibold">ProcureAI</h1>
      <p className="text-gray-500">
        Project shell is running. Auth and the dashboard arrive in Milestone 1.
      </p>
    </main>
  );
}
