import { useEffect, useState } from "react";
import {
  FaUsers,
  FaRobot,
  FaChartLine,
  FaAward
} from "react-icons/fa";

import { getSummary } from "../services/rankingService";

export default function DashboardCards() {

    const [stats,setStats]=useState({

        total:0,

        average:0,

        maximum:0

    });

    useEffect(()=>{

        async function load(){

            try{

                const data=await getSummary();

                setStats(data.statistics);

            }

            catch(err){

                console.log(err);

            }

        }

        load();

    },[]);

    return(

<div className="dashboard-cards">

<div className="dashboard-card">

<FaUsers className="dashboard-icon"/>

<h2>{stats.total_candidates}</h2>

<p>Total Candidates</p>

</div>

<div className="dashboard-card">

<FaChartLine className="dashboard-icon"/>

<h2>{stats.average}</h2>

<p>Average Score</p>

</div>

<div className="dashboard-card">

<FaAward className="dashboard-icon"/>

<h2>{stats.maximum}</h2>

<p>Highest Score</p>

</div>

<div className="dashboard-card">

<FaRobot className="dashboard-icon"/>

<h2>Ready</h2>

<p>AI Status</p>

</div>

</div>

    );

}