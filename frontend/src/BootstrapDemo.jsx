export default function BootstrapDemo() {
  return (
    <main className="container py-5">
      <h1 className="mb-4">SpeakAI</h1>

      <div className="row g-4 align-items-center">
        <div className="col-12 col-md-6">
          <h2>Ingliz tilida gapirishni mashq qiling</h2>
          <p>SpeakAI bilan suhbatlashing va xatolaringizni tahlil qiling.</p>
          <button className="btn btn-primary">Boshlash</button>
        </div>

        <div className="col-12 col-md-6">
          <div className="card">
            <div className="card-body">
              <h3 className="card-title">Daily conversation</h3>
              <p className="card-text">Hello! Tell me about your day.</p>
            </div>
          </div>
        </div>
      </div>
    </main>
  );
}