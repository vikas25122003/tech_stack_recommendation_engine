% Tech Stack Recommendation Knowledge Base

% Facts about technologies
technology(django, backend, python, high_level).
technology(flask, backend, python, high_level).
technology(fastapi, backend, python, high_level).
technology(nodejs, backend, javascript, high_level).
technology(spring_boot, backend, java, high_level).

technology(react, frontend, javascript, high_level).
technology(vue, frontend, javascript, medium_level).
technology(angular, frontend, typescript, high_level).
technology(svelte, frontend, javascript, medium_level).

technology(postgresql, database, sql, relational).
technology(mysql, database, sql, relational).
technology(mongodb, database, nosql, document).
technology(redis, database, nosql, key_value).
technology(sqlite, database, sql, embedded).

technology(docker, deployment, container, standard).
technology(kubernetes, deployment, orchestration, enterprise).
technology(aws, deployment, cloud, enterprise).
technology(heroku, deployment, paas, simple).

% Compatibility rules
compatible(django, postgresql).
compatible(django, mysql).
compatible(flask, postgresql).
compatible(flask, sqlite).
compatible(flask, mysql).
compatible(fastapi, postgresql).
compatible(fastapi, mongodb).
compatible(nodejs, mongodb).
compatible(nodejs, redis).
compatible(nodejs, postgresql).
compatible(spring_boot, postgresql).
compatible(spring_boot, mysql).

compatible(react, django).
compatible(react, flask).
compatible(react, fastapi).
compatible(react, nodejs).
compatible(react, spring_boot).
compatible(vue, flask).
compatible(vue, nodejs).
compatible(vue, django).
compatible(angular, spring_boot).
compatible(angular, nodejs).
compatible(svelte, flask).

% Project type recommendations
recommend_backend(web_app, high, django).
recommend_backend(web_app, medium, flask).
recommend_backend(web_app, low, flask).
recommend_backend(mobile_api, _, fastapi).
recommend_backend(api_service, _, fastapi).
recommend_backend(enterprise_app, high, spring_boot).
recommend_backend(realtime_app, _, nodejs).
recommend_backend(microservices, _, fastapi).
recommend_backend(startup_mvp, low, flask).

% Database recommendations based on scalability
recommend_database(high, relational, postgresql).
recommend_database(high, document, mongodb).
recommend_database(medium, relational, postgresql).
recommend_database(medium, document, mongodb).
recommend_database(low, relational, sqlite).
recommend_database(_, cache, redis).

% Frontend recommendations based on team size
recommend_frontend(large_team, enterprise, angular).
recommend_frontend(large_team, modern, react).
recommend_frontend(medium_team, _, react).
recommend_frontend(medium_team, simple, vue).
recommend_frontend(small_team, _, vue).
recommend_frontend(small_team, lightweight, svelte).

% Deployment recommendations based on scale and budget
recommend_deployment(high, high, kubernetes).
recommend_deployment(high, medium, aws).
recommend_deployment(medium, _, docker).
recommend_deployment(low, low, heroku).

% Security level requirements
high_security_stack(Backend, Database) :-
    technology(Backend, backend, _, _),
    technology(Database, database, _, _),
    compatible(Backend, Database),
    member(Backend, [django, spring_boot, fastapi]).

% Budget-based recommendations
budget_appropriate(low, Tech) :-
    member(Tech, [flask, vue, sqlite, heroku, docker]).

budget_appropriate(medium, Tech) :-
    member(Tech, [django, flask, fastapi, react, vue, postgresql, mysql, mongodb, docker]).

budget_appropriate(high, Tech) :-
    technology(Tech, _, _, _).

% Timeline-based recommendations (fast development)
fast_development(Backend) :-
    member(Backend, [flask, fastapi, django]).

fast_development(Frontend) :-
    member(Frontend, [react, vue]).

% Complete stack validation
valid_stack(Backend, Frontend, Database, Deployment) :-
    technology(Backend, backend, _, _),
    technology(Frontend, frontend, _, _),
    technology(Database, database, _, _),
    technology(Deployment, deployment, _, _),
    compatible(Backend, Database),
    compatible(Frontend, Backend).

% Team size categorization
team_category(Size, small_team) :- Size =< 3.
team_category(Size, medium_team) :- Size > 3, Size =< 8.
team_category(Size, large_team) :- Size > 8.

% Scalability categorization
scalability_level(low, simple).
scalability_level(medium, moderate).
scalability_level(high, enterprise).

% Get full recommendation
full_recommendation(ProjectType, TeamSize, Budget, Scalability, Backend, Frontend, Database, Deployment) :-
    recommend_backend(ProjectType, Scalability, Backend),
    team_category(TeamSize, TeamCat),
    scalability_level(Scalability, ScaleCat),
    recommend_frontend(TeamCat, ScaleCat, Frontend),
    recommend_database(Scalability, relational, Database),
    recommend_deployment(Scalability, Budget, Deployment),
    compatible(Backend, Database),
    compatible(Frontend, Backend),
    budget_appropriate(Budget, Backend),
    budget_appropriate(Budget, Frontend),
    budget_appropriate(Budget, Database),
    budget_appropriate(Budget, Deployment).

% ============================================
% ADVANCED PROLOG CONCEPTS
% ============================================

% 1. RECURSION: Calculate total tech stack cost recursively
% Base case: empty list has cost 0
calculate_stack_cost([], 0).

% Recursive case: add current tech cost and recurse on rest
calculate_stack_cost([Tech|Rest], TotalCost) :-
    tech_cost(Tech, Cost),
    calculate_stack_cost(Rest, RestCost),
    TotalCost is Cost + RestCost.

% Tech costs (in arbitrary units)
tech_cost(django, 50).
tech_cost(flask, 30).
tech_cost(fastapi, 35).
tech_cost(nodejs, 40).
tech_cost(spring_boot, 70).
tech_cost(react, 45).
tech_cost(vue, 35).
tech_cost(angular, 50).
tech_cost(svelte, 30).
tech_cost(postgresql, 40).
tech_cost(mysql, 35).
tech_cost(mongodb, 45).
tech_cost(redis, 30).
tech_cost(sqlite, 10).
tech_cost(docker, 20).
tech_cost(kubernetes, 80).
tech_cost(aws, 100).
tech_cost(heroku, 25).
tech_cost(_, 20). % Default cost for unknown tech

% RECURSION: Count compatible technologies recursively
count_compatible(_, [], 0).
count_compatible(Tech, [H|T], Count) :-
    compatible(Tech, H),
    !,  % Cut to prevent backtracking once we find compatibility
    count_compatible(Tech, T, RestCount),
    Count is RestCount + 1.
count_compatible(Tech, [_|T], Count) :-
    count_compatible(Tech, T, Count).

% RECURSION: Find all technologies in a category
find_all_in_category(Category, TechList) :-
    findall(Tech, technology(Tech, Category, _, _), TechList).

% RECURSION: Check if all techs in list are budget appropriate
all_budget_appropriate(_, []).
all_budget_appropriate(Budget, [Tech|Rest]) :-
    budget_appropriate(Budget, Tech),
    all_budget_appropriate(Budget, Rest).

% 2. NEGATION (Negation-as-Failure): Check incompatibility
% A tech is incompatible if it's NOT compatible
incompatible(Tech1, Tech2) :-
    technology(Tech1, _, _, _),
    technology(Tech2, _, _, _),
    \+ compatible(Tech1, Tech2),
    Tech1 \= Tech2.

% Check if a tech is NOT in budget
not_in_budget(Budget, Tech) :-
    technology(Tech, _, _, _),
    \+ budget_appropriate(Budget, Tech).

% Check if a backend is NOT suitable for project type
unsuitable_backend(ProjectType, Backend) :-
    technology(Backend, backend, _, _),
    \+ recommend_backend(ProjectType, _, Backend).

% Find technologies that are NOT high security
not_high_security(Tech) :-
    technology(Tech, backend, _, _),
    \+ member(Tech, [django, spring_boot, fastapi]).

% Check if a tech stack has NO conflicts
no_conflicts(Backend, Database) :-
    technology(Backend, backend, _, _),
    technology(Database, database, _, _),
    \+ incompatible(Backend, Database).

% 3. CUT OPERATOR: Optimized recommendation with cut to prevent backtracking
% Once we find a suitable backend, don't backtrack
best_backend_for_project(ProjectType, high, spring_boot) :- 
    member(ProjectType, [enterprise_app, fintech_platform, healthcare_app]), !.
best_backend_for_project(ProjectType, _, fastapi) :- 
    member(ProjectType, [api_service, machine_learning_api, mobile_api]), !.
best_backend_for_project(realtime_app, _, nodejs) :- !.
best_backend_for_project(_, low, flask) :- !.
best_backend_for_project(_, _, django).

% Cut to select database based on first matching criterion
best_database(high, _, postgresql) :- !.
best_database(_, nosql, mongodb) :- !.
best_database(low, _, sqlite) :- !.
best_database(_, _, postgresql).

% Cut to prevent checking further rules once security check passes
security_check(Backend, high) :-
    member(Backend, [spring_boot, django]), !.
security_check(Backend, medium) :-
    member(Backend, [fastapi, django, flask]), !.
security_check(_, low).

% Cut to optimize team size categorization
categorize_team(Size, enterprise) :- Size > 15, !.
categorize_team(Size, large) :- Size > 8, !.
categorize_team(Size, medium) :- Size > 3, !.
categorize_team(_, small).

% 4. BACKTRACKING: Find alternative tech stacks
% This predicate will backtrack to find multiple solutions
alternative_backend(ProjectType, Scalability, Backend) :-
    recommend_backend(ProjectType, Scalability, Backend).
alternative_backend(ProjectType, _, Backend) :-
    recommend_backend(ProjectType, _, Backend).

% Find multiple compatible databases (demonstrates backtracking)
find_compatible_databases(Backend, Database) :-
    compatible(Backend, Database),
    technology(Database, database, _, _).

% Generate alternative full stacks (backtracking through all possibilities)
alternative_stack(ProjectType, Budget, Backend, Frontend, Database) :-
    technology(Backend, backend, _, _),
    technology(Frontend, frontend, _, _),
    technology(Database, database, _, _),
    recommend_backend(ProjectType, _, Backend),
    compatible(Backend, Database),
    compatible(Frontend, Backend),
    budget_appropriate(Budget, Backend),
    budget_appropriate(Budget, Frontend),
    budget_appropriate(Budget, Database).

% Backtrack to find all valid deployment options
valid_deployment_option(Scalability, Budget, Deployment) :-
    recommend_deployment(Scalability, Budget, Deployment).
valid_deployment_option(_, Budget, Deployment) :-
    technology(Deployment, deployment, _, _),
    budget_appropriate(Budget, Deployment).

% 5. QUANTIFIERS: Universal and Existential quantification
% Universal quantifier: Check if ALL backends are compatible with a database
all_backends_compatible_with(Database) :-
    forall(
        technology(Backend, backend, _, _),
        compatible(Backend, Database)
    ).

% Check if ALL technologies in a list are within budget
all_within_budget(Budget, TechList) :-
    forall(
        member(Tech, TechList),
        budget_appropriate(Budget, Tech)
    ).

% Check if ALL high-level backends support a specific database
all_high_level_backends_support(Database) :-
    forall(
        technology(Backend, backend, _, high_level),
        compatible(Backend, Database)
    ).

% Existential quantifier: Check if there EXISTS a compatible backend
exists_compatible_backend(Database) :-
    technology(Database, database, _, _),
    technology(Backend, backend, _, _),
    compatible(Backend, Database).

% Check if there EXISTS a low-cost stack for project
exists_low_cost_stack(ProjectType) :-
    technology(Backend, backend, _, _),
    technology(Database, database, _, _),
    recommend_backend(ProjectType, _, Backend),
    compatible(Backend, Database),
    tech_cost(Backend, BCost),
    tech_cost(Database, DCost),
    TotalCost is BCost + DCost,
    TotalCost < 80.

% Check if there EXISTS at least one suitable tech for all categories
exists_complete_stack(ProjectType, Budget) :-
    technology(Backend, backend, _, _),
    technology(Frontend, frontend, _, _),
    technology(Database, database, _, _),
    technology(Deployment, deployment, _, _),
    recommend_backend(ProjectType, _, Backend),
    compatible(Backend, Database),
    compatible(Frontend, Backend),
    budget_appropriate(Budget, Backend),
    budget_appropriate(Budget, Frontend),
    budget_appropriate(Budget, Database),
    budget_appropriate(Budget, Deployment).

% Universal: Check if NO technologies exceed a cost threshold
none_exceed_cost(TechList, MaxCost) :-
    forall(
        member(Tech, TechList),
        (tech_cost(Tech, Cost), Cost =< MaxCost)
    ).

% ============================================
% COMBINED ADVANCED FEATURES
% ============================================

% Use recursion + negation: Find all non-compatible techs
find_incompatible_list(Tech, [], []).
find_incompatible_list(Tech, [H|T], [H|Result]) :-
    \+ compatible(Tech, H),
    find_incompatible_list(Tech, T, Result).
find_incompatible_list(Tech, [H|T], Result) :-
    compatible(Tech, H),
    find_incompatible_list(Tech, T, Result).

% Recursion + Cut: Find first N suitable backends
find_n_backends(_, 0, []) :- !.
find_n_backends(ProjectType, N, [Backend|Rest]) :-
    N > 0,
    technology(Backend, backend, _, _),
    recommend_backend(ProjectType, _, Backend),
    N1 is N - 1,
    find_n_backends(ProjectType, N1, Rest).

% Negation + Quantifiers: Verify no conflicts in stack
verify_no_conflicts(Stack) :-
    forall(
        (member(Tech1, Stack), member(Tech2, Stack), Tech1 \= Tech2),
        \+ incompatible(Tech1, Tech2)
    ).

% Recursion + Backtracking: Generate all possible stacks under budget
generate_budget_stack(ProjectType, Budget, MaxCost, [Backend, Frontend, Database, Deployment]) :-
    alternative_stack(ProjectType, Budget, Backend, Frontend, Database),
    recommend_deployment(_, Budget, Deployment),
    calculate_stack_cost([Backend, Frontend, Database, Deployment], TotalCost),
    TotalCost =< MaxCost.

% Advanced: Recursive depth-first search for optimal stack
optimal_stack_search(ProjectType, Budget, MaxCost, Stack, Cost) :-
    generate_budget_stack(ProjectType, Budget, MaxCost, Stack),
    calculate_stack_cost(Stack, Cost),
    \+ (generate_budget_stack(ProjectType, Budget, MaxCost, OtherStack),
        calculate_stack_cost(OtherStack, OtherCost),
        OtherCost < Cost).
