# eStack — Embedded Engineering Agent Stack

## Architecture

```mermaid
flowchart TD
    H["Agent Harness<br/>模型调用 · 上下文 · 交互环境"] --> D

    subgraph S["Shared eStack"]
        direction TB
        D["embedded-mode<br/>Decision Layer · 工程决策与动态路由"]

        subgraph C[" "]
            direction TB
            subgraph R1[" "]
                direction LR
                SK["Skills"] ~~~ PB["Playbooks"] ~~~ KN["Knowledge"]
            end
            subgraph R2[" "]
                direction LR
                TP["Templates"] ~~~ SC["Schemas"] ~~~ TL["Tools"]
            end
            R1 ~~~ R2
        end

        D --> C

        subgraph E["Python Execution Layer"]
            direction TB
            subgraph E1[" "]
                direction LR
                SM["State Manager"] ~~~ GC["Gate Checker"]
            end
            subgraph E2[" "]
                direction LR
                TR["Tool Runner"] ~~~ EC["Evidence Collector"]
            end
            E1 ~~~ E2
        end

        C ~~~ E
    end

    subgraph P["Target Embedded Project"]
        direction TB
        subgraph P1[" "]
            direction LR
            PC["Project Config"] ~~~ PK["Project Knowledge"]
        end
        subgraph P2[" "]
            direction LR
            TS["Task State"] ~~~ EV["Evidence"]
        end
        subgraph P3[" "]
            direction LR
            FW["Firmware / SDK"] ~~~ BI["Board / Instruments"]
        end
        P1 ~~~ P2
        P2 ~~~ P3
    end

    S <--> P

    style C fill:none,stroke:none
    style R1 fill:none,stroke:none
    style R2 fill:none,stroke:none
    style E1 fill:none,stroke:none
    style E2 fill:none,stroke:none
    style P1 fill:none,stroke:none
    style P2 fill:none,stroke:none
    style P3 fill:none,stroke:none
```
