import Navbar from "../components/Navbar";
import AnimatedBackground from "../components/AnimatedBackground";
import CandidateTable from "../components/CandidateTable";
import DashboardCards from "../components/DashboardCards";
import DashboardCharts from "../components/DashboardCharts";

export default function Dashboard() {

    return (

        <>

            <AnimatedBackground />

            <Navbar />

            <div className="dashboard-page">

                <div className="dashboard-header">

                    <h1>AI Recruitment Dashboard</h1>

                    <p>

                        View ranked candidates, analytics and AI insights.

                    </p>

                </div>

                <DashboardCards />

                <DashboardCharts />

                <CandidateTable />

            </div>

        </>

    );

}