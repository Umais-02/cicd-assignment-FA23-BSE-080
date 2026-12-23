# CI/CD assignment: FA23-BSE-080

A small nginx page that Jenkins packages, tests with Selenium and deploys only when every test passes.

Run the tests by hand:

    docker network create cicd-net
    docker build -t cicd-page . && docker run -d --name cicd-staging --network cicd-net cicd-page
    docker build -t cicd-tests tests
    docker run --rm --network cicd-net -v "$PWD:/work" cicd-tests pytest -v tests/test_site.py
