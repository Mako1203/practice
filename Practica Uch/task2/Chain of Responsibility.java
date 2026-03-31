public abstract class ReportHandler {

    protected ReportHandler next;

    public void setNext(ReportHandler next) {
        this.next = next;
    }

    public void handle(String report) {

        process(report);

        if (next != null)
            next.handle(report);
    }

    protected abstract void process(String report);
}