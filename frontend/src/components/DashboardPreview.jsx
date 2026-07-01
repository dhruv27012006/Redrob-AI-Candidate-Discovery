import { motion } from "framer-motion";
import { FaStar } from "react-icons/fa";

const candidates = [
  {
    rank: 1,
    name: "Sarah Patel",
    score: "98.7",
    skills: "Python • NLP • FastAPI",
    exp: "5 Years",
  },
  {
    rank: 2,
    name: "Rahul Sharma",
    score: "97.4",
    skills: "Machine Learning • SQL",
    exp: "4 Years",
  },
  {
    rank: 3,
    name: "Ananya Gupta",
    score: "96.9",
    skills: "Data Science • AI",
    exp: "6 Years",
  },
  {
    rank: 4,
    name: "John David",
    score: "95.6",
    skills: "Java • Spring Boot",
    exp: "3 Years",
  },
];
export default function DashboardPreview() {

    return(

<section className="dashboard-preview">

<div className="section-title">

<span>AI DASHBOARD</span>

<h2>Top Ranked Candidates</h2>

<p>

Preview how Redrob AI intelligently ranks candidates
using semantic similarity and weighted scoring.

</p>

</div>

<div className="table-container">

<table>

<thead>

<tr>

<th>Rank</th>

<th>Candidate</th>

<th>Score</th>

<th>Skills</th>

<th>Experience</th>

</tr>

</thead>

<tbody>

{

candidates.map((candidate,index)=>(

<motion.tr

key={index}

initial={{opacity:0,x:-40}}

whileInView={{opacity:1,x:0}}

transition={{delay:index*.15}}

viewport={{once:true}}

>

<td>

<div className="rank-badge">

<FaStar/>

{candidate.rank}

</div>

</td>

<td>{candidate.name}</td>

<td className="score">

{candidate.score}

</td>

<td>{candidate.skills}</td>

<td>{candidate.exp}</td>

</motion.tr>

))

}

</tbody>

</table>

</div>

</section>

);

}