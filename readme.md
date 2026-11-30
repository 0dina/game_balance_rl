# Reinforcement Learning-based Game Balance Evaluation System
# 강화학습 기반 게임 밸런스 자동 평가 시스템

---

## Repository status and navigation | 저장소 구성

| Location | Purpose |
| --- | --- |
| [agents/train_ppo.py](agents/train_ppo.py) | PPO reference-player training |
| [agents/rule_based_agent.py](agents/rule_based_agent.py) | Rule-based comparison agent |
| [experiments/balance_sweep.py](experiments/balance_sweep.py) | Enemy HP/damage sweep |
| [evaluation/](evaluation/) | Agent loading and evaluation metrics |
| [analysis/plot_balance.py](analysis/plot_balance.py) | Balance heatmap |
| [detection/state_detector.py](detection/state_detector.py) | State-observation simulation |

**Current reproduction gap:** the scripts import `env.turn_battle_env.TurnBattleEnv`, but that environment module is not included in this repository. The trained `ppo_turn_battle.zip` checkpoint is also not tracked. The experiment description below records the project design; a complete rerun requires restoring the original environment implementation.

현재 저장소에는 전투 환경 모듈이 빠져 있습니다. 환경을 복원한 뒤, 저장소 루트에서 다음 순서로 실행합니다.

```sh
python -m pip install -r requirements.txt
python -m agents.train_ppo
python -m experiments.balance_sweep
```

`env/`는 소스 모듈 경로로 사용할 수 있도록 Git 제외 규칙에서 제거했습니다. 가상환경은 `.venv/`를 사용하세요.

## Overview | 개요
This project implements a reinforcement learning–based framework for
automatically evaluating game balance in a turn-based battle environment.

A trained PPO agent is used as a virtual player to simulate large-scale battles
under different enemy parameter configurations, enabling automatic detection
of difficulty boundaries without human QA.

본 프로젝트는 강화학습 기반 가상 플레이어를 활용하여  
턴제 전투 환경의 난이도와 밸런스를 자동으로 평가하는
시뮬레이션 프레임워크를 구현합니다.

학습된 PPO 에이전트를 기준 플레이어로 사용하여,
적 파라미터 조합에 따른 대규모 전투 시뮬레이션을 수행하고
인간 QA 없이도 난이도 경계를 자동으로 분석할 수 있도록 설계되었습니다.

---

## Motivation | 기획 배경
Game balance testing is traditionally performed through repetitive manual playtesting,
which is time-consuming and subjective.

This project explores whether reinforcement learning agents can serve as
consistent baseline players to automate balance evaluation and difficulty analysis.

게임 밸런스 테스트는 일반적으로 QA 인력이 반복적으로 플레이하며
체감 난이도를 확인하는 방식에 의존해 왔습니다.

본 프로젝트는 강화학습 에이전트를
일관된 기준 플레이어로 활용함으로써,
밸런스 테스트 및 난이도 분석을 자동화할 수 있는지를 탐구합니다.

---

## System Architecture | 시스템 구조

- Turn-based battle environment (Gym-style)
- PPO agent trained as a reference player
- Parameter sweep over enemy HP and damage
- Win-rate–based balance heatmap visualization

- Gym 스타일의 턴제 전투 환경
- 기준 플레이어로 학습된 PPO 에이전트
- 적 HP 및 공격력 파라미터 스윕 실험
- 승률 기반 밸런스 히트맵 시각화

---

## Environment | 환경 설명
- Player actions: attack / defend / heal
- Enemy parameters:
  - HP
  - Damage

- 플레이어 행동: 공격 / 방어 / 회복
- 적 파라미터:
  - 체력(HP)
  - 공격력(Damage)

---

## Experiment | 실험 설계
Enemy HP and damage values are systematically varied.
For each configuration, multiple simulations are executed to measure:

- Win rate
- Average number of turns

The results are visualized as a balance heatmap.

적 체력과 공격력 값을 그리드 형태로 변화시키며,
각 조합에 대해 다수의 시뮬레이션을 수행합니다.

평가 지표:
- 승률
- 평균 전투 턴 수

실험 결과는 히트맵 형태로 시각화되어
난이도 분포를 직관적으로 분석할 수 있습니다.

---

## Key Results | 주요 결과
- Clear difficulty boundaries emerge in the parameter space
- Overpowered, balanced, and unfair regions can be identified automatically
- Reinforcement learning agents can replace repetitive QA playtests

파라미터 공간에서 다음과 같은 난이도 구간이 명확히 구분되었습니다.

- 플레이어가 지나치게 쉽게 승리하는 구간
- 밸런스가 적절한 구간
- 플레이어가 거의 승리할 수 없는 구간

이를 통해 강화학습 기반 자동 플레이어가
반복적인 QA 플레이를 대체할 수 있음을 확인했습니다.

---

## Future Work | 향후 확장
- Integrate perception noise or CV-based state detection
- Extend to other game genres
- Automatic recommendation of balanced parameter ranges

- CV 기반 상태 인식(detection)과의 결합
- 다양한 게임 장르로 확장
- 적정 밸런스 구간 자동 추천 기능 추가
