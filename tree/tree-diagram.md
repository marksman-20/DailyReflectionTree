```mermaid
graph TD
    n1_start([START: Good evening...]) --> n2_axis1_intro

    %% AXIS 1: LOCUS
    subgraph Axis 1: Locus (Victim vs Victor)
        n2_axis1_intro[Reflection: Introduce Agency] --> n3_axis1_q1
        n3_axis1_q1{Q1: Rhythm of your day?}
        n3_axis1_q1 -- "Drove pace" --> n4_axis1_q2_active
        n3_axis1_q1 -- "Reacted" --> n4_axis1_q2_reactive
        n3_axis1_q1 -- "Mixed" --> n4_axis1_q2_mixed
        n3_axis1_q1 -- "Overwhelmed" --> n4_axis1_q2_reactive
        
        n4_axis1_q2_active{Q2a: Encountered friction} --> n5_axis1_decision
        n4_axis1_q2_reactive{Q2b: Disrupted flow} --> n5_axis1_decision
        n4_axis1_q2_mixed{Q2c: Driving vs Reacting} --> n5_axis1_decision
        
        n5_axis1_decision[Decision: Internal vs External?]
        n5_axis1_decision -- "Internal > External" --> n6_axis1_ref_victor
        n5_axis1_decision -- "Otherwise" --> n6_axis1_ref_victim
    end

    n6_axis1_ref_victor --> n7_bridge1
    n6_axis1_ref_victim --> n7_bridge1

    %% AXIS 2: ORIENTATION
    subgraph Axis 2: Orientation (Contribution vs Entitlement)
        n7_bridge1([Bridge 1]) --> n8_axis2_q1
        n8_axis2_q1{Q3: Asked outside core?}
        n8_axis2_q1 -- "Happy/Why/Owe/Teach" --> n10_axis2_decision1
        n8_axis2_q1 -- "Nobody asked" --> n9_axis2_q2_none
        n9_axis2_q2_none{Q4a: Look for ways to help?} --> n13_axis2_decision2
        
        n10_axis2_decision1[Decision: Contrib vs Entitle (Step 1)]
        n10_axis2_decision1 -- "Contrib > 0" --> n11_axis2_q2_contrib
        n10_axis2_decision1 -- "Otherwise" --> n12_axis2_q2_entitle
        
        n11_axis2_q2_contrib{Q4b: Where did energy come from?} --> n13_axis2_decision2
        n12_axis2_q2_entitle{Q4c: What are you not getting?} --> n13_axis2_decision2
        
        n13_axis2_decision2[Decision: Contrib vs Entitle (Step 2)]
        n13_axis2_decision2 -- "Contrib > Entitle" --> n14_axis2_ref_contrib
        n13_axis2_decision2 -- "Otherwise" --> n15_axis2_ref_entitle
    end

    n14_axis2_ref_contrib --> n16_bridge2
    n15_axis2_ref_entitle --> n16_bridge2

    %% AXIS 3: RADIUS
    subgraph Axis 3: Radius (Altrocentric vs Self-centric)
        n16_bridge2([Bridge 2]) --> n17_axis3_q1
        n17_axis3_q1{Q5: Whose outcome?}
        n17_axis3_q1 -- "All options" --> n18_axis3_decision1
        
        n18_axis3_decision1[Decision: Altro vs Self (Step 1)]
        n18_axis3_decision1 -- "Altro > 0" --> n19_axis3_q2_altro
        n18_axis3_decision1 -- "Otherwise" --> n20_axis3_q2_self
        
        n19_axis3_q2_altro{Q6a: How did broader perspective affect?} --> n21_axis3_decision2
        n20_axis3_q2_self{Q6b: What drove narrowing?} --> n21_axis3_decision2
        
        n21_axis3_decision2[Decision: Altro vs Self (Step 2)]
        n21_axis3_decision2 -- "Altro > Self" --> n22_axis3_ref_altro
        n21_axis3_decision2 -- "Otherwise" --> n23_axis3_ref_self
    end

    n22_axis3_ref_altro --> n24_summary
    n23_axis3_ref_self --> n24_summary

    n24_summary[Summary: Path taken] --> n25_end([END])
```
